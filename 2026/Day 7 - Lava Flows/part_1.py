import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from utils import Point, Vector

script_dir = Path(__file__).parent


with open(script_dir / "input.txt") as f:
  instructions = {line.strip() for line in f}


locations: dict[str, Point] = {}

while locations.get("SHOVEL") is None:
  unresolved_instructions = set()
  for instruction in instructions:
    if "is at" in instruction:
      node, loc = instruction.split(" is at ")
      x, y = loc.split(",")
      locations.update({node: Point(int(x), int(y))})
      continue

    if "from" in instruction:
      dest, rest = instruction.split(" is ")
      vec, source = rest.split(" from ")

      if source not in locations:
        unresolved_instructions.add(instruction)
        continue

      x, y = vec.split(",")
      transform = Vector(int(x), int(y))
      locations.update({dest: locations[source].from_transform(transform)})
      continue

    if "between" in instruction:
      dest, rest = instruction.split(" is between ")
      a, b = rest.split(" and ")

      if a not in locations or b not in locations:
        unresolved_instructions.add(instruction)
        continue

      midpoint = locations[a].midpoint(locations[b])
      locations.update({dest: midpoint})
      continue

  instructions = unresolved_instructions

print(f"Shovel located at: {locations['SHOVEL']}")
