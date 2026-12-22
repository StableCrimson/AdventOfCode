import sys
from functools import cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from utils import Grid, Point

script_dir = Path(__file__).parent

with open(script_dir / "input.txt") as f:
  grid = Grid([[c for c in line.strip()] for line in f])


@cache
def num_unique_paths(x: int, y: int) -> int:

  # Coordinate is not a valid path
  if not grid.in_bounds(x, y):
    return 0

  # This path has left the grid
  if y + 1 == grid.rows:
    return 1

  # Calculate the left and right subtrees of this splitter
  if grid[y + 1][x] == "^":
    return num_unique_paths(x - 1, y + 1) + num_unique_paths(x + 1, y + 1)

  # Not invalid, still in the grid, and not a splitter, just propogate
  return num_unique_paths(x, y + 1)


def get_emitter_position(grid: Grid) -> Point[int]:
  for y in range(grid.rows):
    for x in range(grid.columns):
      if grid[y][x] == "S":
        return Point(x, y)

  raise RuntimeError("Emitter was not found in the grid!")


print(num_unique_paths(*get_emitter_position(grid)))
