import sys
from copy import deepcopy
from enum import Enum
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from utils import Grid, Point

script_dir = Path(__file__).parent


class Direction(Enum):
  Up = 1
  Down = 2
  Left = 4
  Right = 8


NEXT_DIRECTION = {
  "Up": Direction.Right,
  "Down": Direction.Left,
  "Left": Direction.Up,
  "Right": Direction.Down,
}


class Guard:
  pos: Point[int]
  direction: Direction
  grid: Grid[str]
  path: Grid[int]
  left_grid: bool
  stuck_in_loop: bool

  def __init__(self, grid: Grid[str]):
    self.grid = grid
    self.pos = self.find_in_grid()
    self.direction = Direction.Up
    self.left_grid = False
    self.stuck_in_loop = False
    self.path = Grid([([0] * self.grid.columns).copy() for _ in range(self.grid.rows)])

  def __str__(self) -> str:
    return f"X: {self.pos.x:03}, Y: {self.pos.y:03}, Direction: {self.direction.name}, Left Grid: {self.left_grid}, Stuck in Loop: {self.stuck_in_loop}"

  def step(self, just_turned: bool = False):

    next_pos = self.next_position()

    if just_turned:
      self.grid[self.pos.y][self.pos.x] = "T"
    else:
      self.grid[self.pos.y][self.pos.x] = "X"

    if self.path[self.pos.y][self.pos.x] & self.direction.value != 0:
      self.stuck_in_loop = True
      return

    # Record the directions we have traversed this cell in.
    # Each cardinal direction is a single bit, since we could possible traverse a cell in more than one direction
    # Ex: We enter a cell from the left, and later in the path we also enter that cell from the top
    self.path[self.pos.y][self.pos.x] |= self.direction.value

    if not next_pos.in_grid_bounds(grid):
      self.left_grid = True
      return

    if self.grid[next_pos.y][next_pos.x] in ["#", "O"]:
      self.direction = NEXT_DIRECTION[self.direction.name]
      self.step(True)
      return

    self.pos = next_pos

  def traverse(self):
    while not (self.left_grid or self.stuck_in_loop):
      self.step()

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
    for y in range(self.grid.rows):
      for x in range(self.grid.columns):
        if self.grid[y][x] == "^":
          return Point(x, y)

    raise RuntimeError("Guard was not found in the grid!")

  def print_path(self):
    for x in range(grid.columns):
      for y in range(grid.rows):
        cell = grid[y][x]

        # Empty spaces or obstacles
        if cell in [".", "#", "O"]:
          print(cell, end="")
          continue

        # Guard
        if x == self.pos.x and y == self.pos.y:
          if self.direction == Direction.Up:
            print("^", end="")
          elif self.direction == Direction.Down:
            print("v", end="")
          elif self.direction == Direction.Left:
            print("<", end="")
          else:
            print(">", end="")
          continue

        # Edge case for properly rendering cells which we've only entered in one direction but left via turn
        if cell == "T":
          print("+", end="")
          continue

        # Otherwise, we've traversed this cell
        vertical = (self.path[y][x] & 0b0011) != 0
        horizontal = (self.path[y][x] & 0b1100) != 0

        if vertical and horizontal:
          print("+", end="")
        elif vertical:
          print("-", end="")
        else:
          print("|", end="")

      print()


with open(script_dir / "input.txt") as f:
  grid = Grid([[c for c in line.strip()] for line in f])


def place_obstacle(x: int, y: int, grid: Grid[str]):
  if grid[y][x] not in ["#", "O", "^"]:
    grid[y][x] = "O"


num_loops = 0

for x in range(grid.columns):
  for y in range(grid.rows):
    new_grid = deepcopy(grid)
    place_obstacle(x, y, new_grid)

    guard = Guard(new_grid)
    guard.traverse()

    if guard.stuck_in_loop:
      print(f"Placing an obstable at ({x:03}, {y:03}) places the guard in a loop")
      # guard.print_path()
      num_loops += 1


print(
  f"There are {num_loops} loops we can create by placing an obstacle in the grid at an arbitrary position"
)
