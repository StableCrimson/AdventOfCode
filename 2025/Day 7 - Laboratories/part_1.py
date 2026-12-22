import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from utils import Grid, Point

script_dir = Path(__file__).parent


def get_emitter_position(grid: Grid) -> Point[int]:
  for y in range(grid.rows):
    for x in range(grid.columns):
      if grid[y][x] == "S":
        return Point(x, y)

  raise RuntimeError("Emitter was not found in the grid!")


with open(script_dir / "input.txt") as f:
  grid = Grid([list(line.strip()) for line in f])

x, y = get_emitter_position(grid)
print(grid)
print(x, y)

grid[y + 1][x] = "|"

num_splits = 0

for i in range(2, len(grid)):
  for j, c in enumerate(grid[i]):
    if grid[i - 1][j] == "|":
      if grid[i][j] == "^":
        num_splits += 1

        if j != 0:
          grid[i][j - 1] = "|"

        if j < grid.columns - 1:
          grid[i][j + 1] = "|"

      else:
        grid[i][j] = "|"


for row in grid:
  print("".join(row))

print(f"The beam was split {num_splits} times")
