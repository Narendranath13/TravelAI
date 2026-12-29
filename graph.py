# Core LangGraph building blocks:
# - StateGraph: builds a workflow graph backed by a shared state schema
# - START: special marker for the entry point of the graph
# - END: special marker for where the graph finishes
from langgraph.graph import StateGraph, START, END

# Import our shared state definition (unchanged from Lesson 2)
from state import TravelState

# Import our three node functions from the `agents` package
from agents.research_agent import research_node
from agents.accommodation_agent import accommodation_node
from agents.itinerary_agent import itinerary_node


# 1. Dynamic agent selection (conditional fan-out)
#    `-> list[str]` is a return type hint meaning "returns a list of strings"
#    (TypeScript equivalent: `function selectAgents(state: TravelState): string[]`).
#
#    Unlike Lesson 2 where we returned ONE node name, here we return a LIST
#    of nodes to run in parallel in the first superstep.
def select_agents(state: TravelState) -> list[str]:
    if state["days"] > 1:
        print("Selected agents: Research + Accommodation")
        return ["research", "accommodation"]

    print("Selected agents: Research only")
    return ["research"]


# 2. Initialize the graph builder with the shared TravelState schema
builder = StateGraph(TravelState)


# 3. Register our three agent nodes (passing function references, not calling them)
builder.add_node("research", research_node)
builder.add_node("accommodation", accommodation_node)
builder.add_node("itinerary", itinerary_node)


# 4. Conditional fan-out from START:
#    LangGraph calls `select_agents(state)` at the start of the workflow and
#    schedules ONLY the returned nodes in parallel.
#    For 1-day trips, `accommodation` is never scheduled at all!
builder.add_conditional_edges(
    START,
    select_agents,
    {
        "research": "research",
        "accommodation": "accommodation",
    },
)


# 5. Connect each research node to `itinerary`.
#    IMPORTANT — Why two separate edges instead of `["research", "accommodation"]`?
#    - V1's list edge explicitly waits for BOTH nodes, so a 1-day trip (where
#      `accommodation` never runs) would leave `itinerary` unscheduled.
#    - Separate edges allow LangGraph to run whichever agents were selected in
#      the same superstep, merge their updates, and then run `itinerary` ONCE
#      in the next superstep.
builder.add_edge("research", "itinerary")
builder.add_edge("accommodation", "itinerary")


# 6. Complete the workflow after the itinerary is generated
builder.add_edge("itinerary", END)


# 7. Compile the graph into a runnable object
graph = builder.compile()
