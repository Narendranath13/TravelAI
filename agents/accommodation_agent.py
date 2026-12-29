# Import the shared state schema from `state.py`
from state import TravelState


def accommodation_node(state: TravelState):
    """Simulated accommodation agent node.

    Reads `destination` and `travellers` from the shared state and returns
    a partial update containing only the `accommodation` key.
    """
    print("Accommodation agent started...")

    # Read the values this node needs from the shared state dictionary
    destination = state["destination"]
    travellers = state["travellers"]

    # Build a simulated (hardcoded) response using a multiline f-string
    # (equivalent to a template literal in JavaScript).
    accommodation_result = f"""
    Sample accommodation options in {destination}
    for {travellers} travellers:

    1. Sample Tea Estate Homestay
    2. Sample Hill View Cottage
    3. Sample Budget Hotel

    These are simulated results.
    """

    # Return only the `accommodation` update — LangGraph merges it into TravelState.
    return {
        "accommodation": accommodation_result
    }
