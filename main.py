import sys
from pathlib import Path

line = (Path(__file__).resolve().parent / "entry.txt").read_text().rstrip("\n")
if len(line) > 200:  # bounty cap
    print("error: line exceeds 200 characters", file=sys.stderr)
    sys.exit(1)
print(line, end="\n")
