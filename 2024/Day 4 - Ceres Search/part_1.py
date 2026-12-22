import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from utils import Grid

script_dir = Path(__file__).parent

TARGET = "XMAS"

with open(script_dir / "input.txt") as f:
  grid = Grid([list(line.strip()) for line in f])


def find_match(index, x, y, x_step, y_step) -> int:

  # We didn't find the character we were looking for. This direction doesn't have a match
  if grid[y][x] != TARGET[index]:
    return 0

  # We matched AND it's the last character, this search found 'XMAS'!
  if grid[y][x] == TARGET[-1]:
    return 1

  next_x = x + x_step
  next_y = y + y_step

  # We matched and it's not the last character, but will the next spot be out of bounds?
  if not grid.in_bounds(next_x, next_y):
    return 0

  # Nope! It's in bounds, so let's check it next
  return find_match(index + 1, next_x, next_y, x_step, y_step)


def search_grid() -> int:

  matches = 0

  for x in range(grid.rows):
    for y in range(grid.columns):
      matches += find_match(0, x, y, -1, 0)  # Left
      matches += find_match(0, x, y, 1, 0)  # Right
      matches += find_match(0, x, y, 0, -1)  # Up
      matches += find_match(0, x, y, 0, 1)  # Down

      # Diagonal
      matches += find_match(0, x, y, -1, -1)
      matches += find_match(0, x, y, -1, 1)
      matches += find_match(0, x, y, 1, -1)
      matches += find_match(0, x, y, 1, 1)

  return matches


print(search_grid())
