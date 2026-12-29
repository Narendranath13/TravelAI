# Built-in Python module for running external programs (like Node.js, Git, or Gemini CLI)
# and capturing their output.
# JavaScript equivalent: `child_process.execFileSync()` / `child_process.spawn()`.
import subprocess


# Run `node --version` as a separate process:
# - First argument: list of command + arguments (avoids unnecessary shell parsing)
# - capture_output=True: capture stdout and stderr instead of printing them straight through
# - text=True: return strings instead of raw bytes
result = subprocess.run(
    ["node", "--version"],
    capture_output=True,
    text=True,
)

# `result.stdout` holds the program's standard output.
# `result.stderr` holds any error messages.
# `result.returncode` holds the exit code (0 = success, non-zero = error).
print(result.stdout)
