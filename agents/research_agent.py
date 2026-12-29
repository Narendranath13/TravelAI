# Import the autonomous research agent class from `gpt-researcher`
from gpt_researcher import GPTResearcher

# Import our shared state schema from `state.py`
from state import TravelState


# Notice `async def` — this node is now asynchronous because it makes real
# network calls to Gemini and Tavily (unlike the simulated Lesson 2 function).
# The return shape (`{"research": report}`) stays EXACTLY the same, so
# `graph.py` and the other agents don't need any changes!
async def research_node(state: TravelState):
    """Real research agent node powered by GPT Researcher."""
    print("Research agent started...")

    # Read trip details from the shared TravelState dictionary
    origin = state["origin"]
    destination = state["destination"]
    days = state["days"]
    transport = state["transport"]
    travellers = state["travellers"]

    # Build a dynamic research prompt using a multiline f-string (JS template literal)
    query = f"""
    Research a {days}-day trip from {origin} to {destination}.

    Number of travellers: {travellers}
    Transport: {transport}

    Find:
    1. Recommended tourist attractions
    2. Recommended travel routes
    3. Approximate travel duration
    4. Nearby attractions that can be grouped
    5. Opening hours and travel restrictions
    6. Reliable source links

    Do not prepare the final itinerary.
    Do not search for accommodation.
    Do not calculate the budget.

    Mark uncertain information clearly.
    Keep the report concise.
    """

    # Wrap external API calls in `try / except` (similar to `try / catch` in JS).
    # `raise` re-throws the error so LangGraph stops instead of continuing
    # with empty/broken research data.
    try:
        # Instantiate GPTResearcher (no `new` keyword needed in Python)
        researcher = GPTResearcher(
            query=query,
            report_type="research_report",
        )

        # Perform web research and generate the final report
        await researcher.conduct_research()
        report = await researcher.write_report()

        print("Research agent completed!")

        # Return only the `research` key — LangGraph merges it into TravelState
        return {
            "research": report
        }
    except Exception as error:
        print(f"Research failed: {error}")
        raise
