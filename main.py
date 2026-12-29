# Built-in modules:
import asyncio          # Run asynchronous workflows (`async/await`)
import time             # High-precision timer for measuring execution duration
from pathlib import Path  # File and directory utilities (like `path` + `fs` in Node.js)

# Load `.env` BEFORE importing `graph` so all API keys and GPT Researcher
# configuration variables are available when modules initialize.
from dotenv import load_dotenv

load_dotenv()

# Import the compiled V2 dynamic LangGraph workflow from `graph.py`
from graph import graph


async def main():
    print("\nAI TRAVEL ITINERARY PLANNER - V2\n")

    # 1. Collect user input (`.strip()` is like `.trim()` in JavaScript)
    origin = input("Starting location: ").strip()
    destination = input("Destination: ").strip()
    days = int(input("Number of days: "))
    travellers = int(input("Number of travellers: "))
    transport = input("Transport type: ").strip()

    # 2. Validate user input (`not origin` is like `!origin` in JavaScript)
    if not origin or not destination:
        raise ValueError("Travel locations are required")

    if days < 1 or travellers < 1:
        raise ValueError("Days and travellers must be positive")

    if not transport:
        raise ValueError("Transport type is required")

    # 3. Initialize shared state matching `TravelState`
    initial_state = {
        "origin": origin,
        "destination": destination,
        "days": days,
        "travellers": travellers,
        "transport": transport,
        "research": "",
        "accommodation": "",
        "itinerary": "",
    }

    # 4. Execution monitoring setup
    start_time = time.perf_counter()
    result = initial_state.copy()   # Shallow copy (like `{ ...initialState }` in JS)
    executed_agents = []            # Track completed node names (like `const executedAgents = []`)

    print("\nStarting workflow...\n")

    # 5. Stream graph execution in real time
    async for update in graph.astream(
        initial_state,
        stream_mode="updates",
    ):
        for node_name, node_output in update.items():
            executed_agents.append(node_name)   # Like `.push()` in JS
            print(f"\nCompleted: {node_name}")
            result.update(node_output)          # Like `Object.assign(result, nodeOutput)`

    # 6. Calculate total execution time in seconds
    total_time = time.perf_counter() - start_time

    # 7. Display itinerary
    itinerary = result["itinerary"]
    if not itinerary:
        raise RuntimeError("Itinerary was not generated")

    print("\nFINAL ITINERARY\n")
    print(itinerary)

    # 8. Save output to `output/itinerary.md`
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    output_file = output_dir / "itinerary.md"
    output_file.write_text(itinerary, encoding="utf-8")

    # 9. Display execution summary (`len()` is like `.length` in JS)
    print("\nEXECUTION SUMMARY")
    print(f"Trip duration: {days} days")
    print(f"Executed agents: {executed_agents}")
    print(f"Total agents: {len(executed_agents)}")
    print(f"Execution time: {total_time:.2f}s")
    print(f"Saved to: {output_file}")


if __name__ == "__main__":
    # Top-level error handler (like `try/catch` + `process.exit(1)` in Node.js)
    try:
        asyncio.run(main())
    except Exception as error:
        print(f"\nWorkflow failed: {error}")
        raise SystemExit(1)
