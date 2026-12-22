import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from utils import Grid, Point, Vector

script_dir = Path(__file__).parent

with open(script_dir / "input.txt") as f:
  grid = Grid([list(line.strip()) for line in f])

tree_coords: list[Point] = []

for y in range(len(grid)):
  for x in range(len(grid[0])):
    if grid[y][x] == "#":
      tree_coords.append(Point(x, y))

squares_found = 0

for row_idx in range(len(grid[0])):
  corners_in_row = [point for point in tree_coords if point.y == row_idx]

  if len(corners_in_row) == 0:
    continue

  for i, top_left in enumerate(corners_in_row):
    if i == len(corners_in_row) - 1:
      continue

    corners_to_right = corners_in_row[i + 1 :]

    for top_right in corners_to_right:
      dist = top_right.x - top_left.x

      # Bottom corners would be outside grid, stop checking
      if top_left.y + dist >= grid.rows:
        continue

      bottom_left = top_left.from_transform(Vector(0, dist))
      bottom_right = top_right.from_transform(Vector(0, dist))

      if bottom_left in tree_coords and bottom_right in tree_coords:
        squares_found += 1

print(f"Found {squares_found} squares")
