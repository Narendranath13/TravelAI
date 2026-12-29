# Mock workflow tests for V2 dynamic orchestration.
# Runs completely offline with ZERO API quota usage!
import asyncio

from langgraph.graph import StateGraph, START, END

from state import TravelState


# Tracks which mock nodes ran during each test case
executed = []


async def mock_research(state: TravelState):
    """Simulated GPT Researcher node."""
    executed.append("research")
    await asyncio.sleep(2)
    return {
        "research": "Mock research report"
    }


async def mock_accommodation(state: TravelState):
    """Simulated Browser Use node."""
    executed.append("accommodation")
    await asyncio.sleep(3)
    return {
        "accommodation": "Mock accommodation report"
    }


async def mock_itinerary(state: TravelState):
    """Simulated Gemini CLI node. Verifies required inputs arrived."""
    executed.append("itinerary")

    # `assert` checks a condition and raises AssertionError if False
    # (similar to `expect(...).toBeTruthy()` in Jest).
    assert state["research"]

    if state["days"] > 1:
        assert state["accommodation"]

    return {
        "itinerary": "Mock final itinerary"
    }


def select_agents(state: TravelState):
    """Conditional fan-out routing function (same logic as graph.py)."""
    if state["days"] > 1:
        return ["research", "accommodation"]
    return ["research"]


# Build the V2 graph using the mock nodes
builder = StateGraph(TravelState)

builder.add_node("research", mock_research)
builder.add_node("accommodation", mock_accommodation)
builder.add_node("itinerary", mock_itinerary)

builder.add_conditional_edges(
    START,
    select_agents,
    {
        "research": "research",
        "accommodation": "accommodation",
    },
)

builder.add_edge("research", "itinerary")
builder.add_edge("accommodation", "itinerary")
builder.add_edge("itinerary", END)

graph = builder.compile()


async def test_trip(days):
    """Verify the right agents run (and itinerary runs once) for a given trip length."""
    executed.clear()

    state = {
        "origin": "Coimbatore",
        "destination": "Valparai",
        "days": days,
        "travellers": 2,
        "transport": "Bike",
        "research": "",
        "accommodation": "",
        "itinerary": "",
    }

    result = await graph.ainvoke(state)

    assert result["itinerary"]
    assert executed.count("itinerary") == 1
    assert executed.count("research") == 1

    if days == 1:
        # JS equivalent: expect(executed).not.toContain("accommodation");
        assert "accommodation" not in executed
    else:
        assert executed.count("accommodation") == 1

    print(f"PASS: {days}-day trip")
    print(f"Executed: {executed}")


async def main():
    await test_trip(1)
    await test_trip(2)
    await test_trip(3)
    print("All workflow tests passed!")


if __name__ == "__main__":
    asyncio.run(main())
