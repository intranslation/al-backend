"""Run every quality check and report all failures at once."""

import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CHECKS = {
    "Lint": ["-m", "ruff", "check", "."],
    "Format": ["-m", "ruff", "format", "--check", "."],
    "Types": ["-m", "mypy", "."],
    "Django": ["manage.py", "check"],
    "Migrations": ["manage.py", "makemigrations", "--check", "--dry-run"],
    "Tests": ["-m", "pytest", "-q"],
}


def run_check(arguments: list[str]) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        [sys.executable, *arguments],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )


def main() -> int:
    with ThreadPoolExecutor() as executor:
        results = dict(zip(CHECKS, executor.map(run_check, CHECKS.values()), strict=True))

    failed = [name for name, result in results.items() if result.returncode != 0]

    for name in failed:
        print(f"\n=== {name} ===", flush=True)
        sys.stdout.buffer.write(results[name].stdout)
        sys.stdout.buffer.flush()

    print()
    for name in results:
        print(f"{'FAIL' if name in failed else 'ok':<5}{name}")

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
