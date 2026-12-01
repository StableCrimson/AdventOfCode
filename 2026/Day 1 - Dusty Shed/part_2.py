from collections import Counter
from pathlib import Path

script_dir = Path(__file__).parent

with open(script_dir / "input.txt") as f:
  ids = [int(line) for line in f]

product = 1

# There's no `least_common` built into Counter
# So just counting occurences of all keys and sorting them
# via `most_common` and pulling the last 3 elements
for id, _count in Counter(ids).most_common()[-3:]:
  product *= id

print(product)
