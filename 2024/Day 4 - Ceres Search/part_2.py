import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from utils import Grid

script_dir = Path(__file__).parent

with open(script_dir / "input.txt") as f:
  grid = Grid([list(line.strip()) for line in f])


# Is the current point on the grid on the edge of it?
def is_on_edge(x, y) -> bool:
  return x in [0, grid.columns - 1] or y in [0, grid.rows - 1]


def test_diagonals(x, y):

  # If the 'A' is on the edge, then at least 2 of the
  # corners must be out of bounds, and therefore we can't
  # have a match
  if is_on_edge(x, y):
    return False

  legal_characters = {"M", "S"}

  upper_left = grid[y - 1][x - 1]
  lower_right = grid[y + 1][x + 1]

  upper_right = grid[y - 1][x + 1]
  lower_left = grid[y + 1][x - 1]

  # ? . .
  # . A .
  # . . .
  if upper_left not in legal_characters:
    return False

  # ! . .
  # . A .
  # . . ?
  if lower_right != legal_characters.difference(upper_left).pop():
    return False

  # ! . ?
  # . A .
  # . . !
  if upper_right not in legal_characters:
    return False

  # ! . !
  # . A .
  # ? . !
  if lower_left != legal_characters.difference(upper_right).pop():  # noqa: SIM103
    return False

  # ! . !
  # . A .
  # ! . !
  return True


def search_grid() -> int:

  matches = 0

  for x in range(grid.rows):
    for y in range(grid.columns):
      if grid[y][x] != "A":
        continue

      matches += 1 if test_diagonals(x, y) else 0

  return matches


print(search_grid())
