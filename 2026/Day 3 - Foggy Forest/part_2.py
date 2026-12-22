import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from utils import Grid, Point, Vector

script_dir = Path(__file__).parent

with open(script_dir / "input.txt") as f:
  grid = Grid([list(line.strip()) for line in f])

tree_coords: list[Point[int]] = []

for y in range(len(grid)):
  for x in range(len(grid[0])):
    if grid[y][x] == "#":
      tree_coords.append(Point(x, y))

squares_found = 0

for point_a in tree_coords:
  upper_rightmost_points = [
    p for p in tree_coords if p.x > point_a.x and p.y <= point_a.y
  ]

  for point_b in upper_rightmost_points:
    # NOTE: Negating dy because we're using screenspace coords
    transform = Vector(abs(point_b.x - point_a.x), -abs(point_b.y - point_a.y))
    transform = transform.rotate_90_clockwise()
    point_c = point_b.from_transform(transform)
    transform = transform.rotate_90_clockwise()
    point_d = point_c.from_transform(transform)

    b_exists = point_b.in_grid_bounds(grid) and grid[point_b.y][point_b.x] == "#"
    c_exists = point_c.in_grid_bounds(grid) and grid[point_c.y][point_c.x] == "#"
    d_exists = point_d.in_grid_bounds(grid) and grid[point_d.y][point_d.x] == "#"

    if b_exists and c_exists and d_exists:
      squares_found += 1


print(f"Found {squares_found} squares")
