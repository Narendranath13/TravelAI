# Built-in modules:
# - subprocess: run external CLI tools (Gemini CLI) from Python
# - json: parse JSON strings into Python dictionaries (like `JSON.parse()` in JS)
import subprocess
import json

# Load `.env` so GEMINI_API_KEY is available to the `gemini` CLI subprocess
from dotenv import load_dotenv

load_dotenv()


def main():
    prompt = """
    Create a sample two-day travel itinerary from Coimbatore to Valparai by bike.
    Include morning, afternoon and evening plans.
    Do not calculate the budget.
    """

    # Run Gemini CLI in headless (non-interactive) mode:
    #   gemini -p "<prompt>" --output-format json
    # Passing arguments as a list prevents shell-quoting issues.
    # `timeout=180` stops the process if it takes longer than 180 seconds.
    result = subprocess.run(
        [
            "gemini",
            "-m",
            "gemini-3.5-flash-lite",
            "-p",
            prompt,
            "--output-format",
            "json",
        ],
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        timeout=180,
    )

    # Exit code 0 means success; anything else means the CLI failed.
    if result.returncode != 0:
        raise RuntimeError(f"Gemini CLI failed: {result.stderr}")

    # Parse the JSON string returned on stdout into a Python dictionary.
    # JavaScript equivalent: const data = JSON.parse(result.stdout);
    data = json.loads(result.stdout)

    # Print the generated text inside the "response" field
    print(data["response"])


if __name__ == "__main__":
    main()
