# `TypedDict` lets us define the shape (keys + value types) of a Python dictionary.
# Think of it like a TypeScript `interface` for a plain object:
#   interface TravelState {
#     origin: string;
#     destination: string;
#     days: number;
#     ...
#   }
# Note: TypedDict helps editors and humans understand the data shape,
# but Python does NOT automatically validate types at runtime.
from typing import TypedDict


# This is the shared state container passed through every node in our LangGraph workflow.
# Think of it like a Zustand/Redux store:
# - Each node receives the current state
# - Each node reads what it needs
# - Each node returns ONLY the keys it wants to update (LangGraph merges them in)
class TravelState(TypedDict):
    # --- Trip input details (provided when starting the graph) ---
    origin: str        # Starting city, e.g. "Coimbatore"
    destination: str   # Target destination, e.g. "Valparai"
    days: int          # Trip duration in days (like `number` in TS)
    travellers: int    # Number of people travelling
    transport: str     # Mode of travel, e.g. "Bike"

    # --- Outputs populated step-by-step by each agent node ---
    research: str       # Filled by research_node
    accommodation: str  # Filled by accommodation_node
    itinerary: str      # Filled by itinerary_node
