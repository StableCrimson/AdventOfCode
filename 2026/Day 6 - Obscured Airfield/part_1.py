import math
from pathlib import Path

script_dir = Path(__file__).parent

with open(script_dir / "input.txt") as f:
  raw_light_map = {
    line.split("-")[0]: set(line.strip().split("-")[1].split(",")) for line in f
  }

light_map = raw_light_map.copy()

for light, connections in raw_light_map.items():
  for connection in connections:
    if connection not in light_map:
      light_map.update({connection: {light}})
    elif light not in light_map[connection]:
      light_map[connection].add(light)

corner = None
visited = set()

"""
Grid is a square, so # of lights in the grid is a perfect square x
Grid is n*n where n is the square root of x
The center of the grid is at (n/2, n/2), so there are n-1 "rings" of lights around it
3 3 3 3 3
3 2 2 2 3
3 2 1 2 3
3 2 2 2 3
3 3 3 3 3

A light is always connected to all of its neighbors. So:
- A light with 2 connections must be a corner of the outermost ring of the grid
- The lights connected to a corner must also share a connection with another corner
- The lights connected to a corner in the same ring must share a corner with the
  corner of the inner ring

  C E E E C
  E C E C E
  E E C E E
  E C E C E
  C E E E C
  

If we drill down through the corners n-1 times, the next corner
we derive will be the center of the grid
"""
num_lights = len(light_map.keys())
grid_side_length = int(math.sqrt(num_lights))
num_rings = (grid_side_length - 1) // 2

# Find any one corner on the outermost ring
for light, connections in light_map.items():
  if len(connections) == 2:
    corner = light
    break

assert corner is not None  # For the type checker

for _ in range(num_rings):
  visited.add(corner)

  # Any neighbors of the new corner that haven't already been visited
  # must be in the same ring as this corner
  neighbors_in_ring = light_map[corner].difference(visited)
  neighbors_edges = set()

  for neighbor in neighbors_in_ring:
    if len(neighbors_edges) == 0:
      neighbors_edges = light_map[neighbor]
      continue

    # Only keeping shared edges will discard any non-corners
    neighbors_edges.intersection_update(light_map[neighbor])

  # This set now contains 2 corners. Discarding the current corner
  # leaves us with the corner of the next inner ring
  neighbors_edges.discard(corner)
  corner = neighbors_edges.pop()
  visited.update(neighbors_in_ring)

print(corner)
