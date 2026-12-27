"""Run with: uv run python -m python_playground Rik"""

import sys

from python_playground import greet


def main() -> None:
    print(greet(sys.argv[1] if len(sys.argv) > 1 else "world"))


if __name__ == "__main__":
    main()
