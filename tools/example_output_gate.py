"""Sample gate: block a publish step when the upload caption file is missing or empty.

Usage: python tools/example_output_gate.py <video file>
Looks for <video name>_caption.txt in the same folder. Exit 0 = pass, 1 = fail.
"""
import sys
from pathlib import Path


def check(video: Path) -> list[str]:
    problems = []
    if not video.exists():
        problems.append(f"video not found: {video}")
        return problems
    caption = video.with_name(video.stem + "_caption.txt")
    if not caption.exists():
        problems.append(f"missing caption file: {caption.name}")
    elif not caption.read_text(encoding="utf-8").strip():
        problems.append(f"caption file is empty: {caption.name}")
    return problems


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    problems = check(Path(sys.argv[1]))
    if problems:
        for p in problems:
            print(f"[FAIL] {p}")
        return 1
    print("[PASS] caption file present")
    return 0


if __name__ == "__main__":
    sys.exit(main())
