import math
from dataclasses import dataclass
from pathlib import Path
from typing import Self


@dataclass
class Vector[T: (int, float)]:
  x: T
  y: T

  def magnitude(self, other: Self) -> float:
    return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)

  def rotate_90_clockwise(self) -> "Vector[T]":
    return Vector(self.y, -self.x)

  def __add__(self, other):
    return Vector(self.x + other.x, self.y + other.y)

  def __str__(self) -> str:
    return f"[{self.x}, {self.y}]"

  def __eq__(self, other) -> bool:
    return self.x == other.x and self.y == other.y


@dataclass
class Point[T: (int, float)]:
  x: T
  y: T

  def distance(self, other: Self) -> float:
    return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)

  def in_grid_bounds(self, grid: list[list[str]]) -> bool:
    if self.x < 0 or self.x >= len(grid[0]):
      return False

    return self.y >= 0 and self.y < len(grid)

  def from_transform(self, vec: Vector[T]) -> "Point[T]":
    # NOTE: Subtracting because screenspace coords
    # Lower y = higher up
    return Point(self.x + vec.x, self.y - vec.y)

  def __str__(self) -> str:
    return f"({self.x}, {self.y})"

  def __eq__(self, other) -> bool:
    return self.x == other.x and self.y == other.y


script_dir = Path(__file__).parent

with open(script_dir / "input.txt") as f:
  grid = [list(line.strip()) for line in f]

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
    transform = Vector(abs(point_b.x - point_a.x), abs(point_b.y - point_a.y))
    transform = transform.rotate_90_clockwise()
    point_c = point_b.from_transform(transform)
    transform = transform.rotate_90_clockwise()
    point_d = point_c.from_transform(transform)

    b_exists = point_b.in_grid_bounds(grid) and grid[point_b.y][point_b.x] == "#"
    c_exists = point_c.in_grid_bounds(grid) and grid[point_c.y][point_c.x] == "#"
    d_exists = point_d.in_grid_bounds(grid) and grid[point_d.y][point_d.x] == "#"

    if b_exists and c_exists and d_exists:
      print(f"Found square: A{point_a} B{point_b} C{point_c} D{point_d}")
      squares_found += 1


print(f"Found {squares_found} squares")
