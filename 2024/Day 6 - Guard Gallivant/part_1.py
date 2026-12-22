import sys
from enum import Enum
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from utils import Grid, Point

script_dir = Path(__file__).parent


class Direction(Enum):
  Up = 0
  Down = 1
  Left = 2
  Right = 3


NEXT_DIRECTION: list[Direction] = [
  Direction.Right,
  Direction.Left,
  Direction.Up,
  Direction.Down,
]


class Guard:
  pos: Point
  direction: Direction
  grid: Grid[str]

  def __init__(self, grid: Grid[str]):
    self.grid = grid
    self.pos = self.find_in_grid()
    self.direction = Direction.Up

  def __str__(self) -> str:
    return f"X: {self.pos.x:03}, Y: {self.pos.y:03}, Direction: {self.direction.name}"

  def step(self):

    next_pos = self.next_position()
    self.grid[self.pos.y][self.pos.x] = "X"

    if not next_pos.in_grid_bounds(self.grid):
      raise RuntimeError("Guard has left the grid!")

    if grid[next_pos.y][next_pos.x] == "#":
      self.direction = NEXT_DIRECTION[self.direction.value]
      self.step()
      return

    self.pos = next_pos

  def next_position(self) -> Point[int]:
    if self.direction == Direction.Up:
      return Point(self.pos.x, self.pos.y - 1)
    if self.direction == Direction.Down:
      return Point(self.pos.x, self.pos.y + 1)
    if self.direction == Direction.Left:
      return Point(self.pos.x - 1, self.pos.y)
    if self.direction == Direction.Right:
      return Point(self.pos.x + 1, self.pos.y)

    return Point(0, 0)  # Unreachable

  def find_in_grid(self) -> Point[int]:
    for y in range(grid.rows):
      for x in range(grid.columns):
        if grid[y][x] == "^":
          return Point(x, y)

    raise RuntimeError("Guard was not found in the grid!")


with open(script_dir / "input.txt") as f:
  grid = Grid([[c for c in line.strip()] for line in f])

guard = Guard(grid)

try:
  while True:
    guard.step()
except RuntimeError as _:
  # Guard has left the grid
  print("\n".join("".join(row) for row in grid))
  print()

num_spaces = sum([row.count("X") for row in grid])
print(num_spaces)
