"""Claude Code hook: format the Python file that was just edited."""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

COMMANDS = [
    ["check", "--select", "I", "--fix"],
    ["format"],
]


def main() -> int:
    event = json.load(sys.stdin.buffer)
    path = Path(event["tool_input"]["file_path"]).resolve()

    if path.suffix != ".py" or not path.is_relative_to(ROOT) or not path.is_file():
        return 0

    for command in COMMANDS:
        result = subprocess.run(
            [sys.executable, "-m", "ruff", *command, "--quiet", "--force-exclude", str(path)],
            cwd=ROOT,
            capture_output=True,
            check=False,
        )
        if result.returncode != 0:
            sys.stderr.buffer.write(result.stdout + result.stderr)
            return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())
