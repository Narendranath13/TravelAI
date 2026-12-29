# Built-in Python library for asynchronous programming (async/await).
# No extra installation is needed.
import asyncio

# Load environment variables from `.env` BEFORE importing GPTResearcher,
# so FAST_LLM, SMART_LLM, EMBEDDING, RETRIEVER, and API keys are already set
# when the package initializes.
from dotenv import load_dotenv

load_dotenv()

# Import the autonomous research agent class from the `gpt-researcher` package.
# Similar to JavaScript: import { GPTResearcher } from "gpt-researcher";
from gpt_researcher import GPTResearcher


# `async def` defines an asynchronous function (like `async function main()` in JS).
async def main():
    query = """
    Research tourist attractions in Valparai, Tamil Nadu, India.

    Find:
    - Five popular tourist attractions
    - Recommended route from Coimbatore
    - Approximate travel duration
    - Important travel restrictions
    - Source links

    Keep the report concise.
    Do not calculate the budget.
    """

    # Create an instance of GPTResearcher (Python doesn't use the `new` keyword).
    # JS equivalent: const researcher = new GPTResearcher({ query, report_type: ... });
    researcher = GPTResearcher(
        query=query,
        report_type="research_report",
    )

    # Step 1: Conduct web research (generates search queries, queries Tavily,
    # scrapes pages, and filters relevant passages using embeddings).
    await researcher.conduct_research()

    # Step 2: Generate a readable markdown report from the collected sources.
    report = await researcher.write_report()

    print(report)


# In Python, calling `main()` alone only returns a coroutine object — it does NOT run it.
# `asyncio.run(main())` creates an event loop, executes `main()`, and closes the loop.
asyncio.run(main())
