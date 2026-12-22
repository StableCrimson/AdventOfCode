import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from utils import tri, triangular_root

script_dir = Path(__file__).parent


with open(script_dir / "input.txt") as f:
  seed, start, length = [line.strip().split(": ")[1] for line in f]

password = ""
start = int(start) + 100_000_000_000_000
length = int(length)


def reduce_index(idx: int, seed: str) -> int:
  while idx >= len(seed):
    n = math.floor(triangular_root(idx - len(seed)))
    end = len(seed) + int(tri(n + 1))
    idx = n + (end - idx - 1)

  return idx


for i in range(length):
  password += seed[reduce_index(start + i - 1, seed)]

print(password)
