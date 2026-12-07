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

  @classmethod
  def from_points(cls, a: Point[T], b: Point[T]) -> "Vector[T]":
    return cls(b.x - a.x, b.y - a.y)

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
    return Point(self.x + vec.x, self.y + vec.y)

  def __str__(self) -> str:
    return f"({self.x}, {self.y})"

  def __eq__(self, other) -> bool:
    return self.x == other.x and self.y == other.y


@dataclass
class Lights:
  light_map: dict[str, set[str]]
  grid: dict[str, Point[int]]

  @property
  def num_lights(self) -> int:
    return len(self.light_map.keys())

  @property
  def grid_side_length(self) -> int:
    return int(math.sqrt(self.num_lights))

  @classmethod
  def from_manual(cls, manual: list[str]) -> Self:
    raw_light_map = {
      line.split("-")[0]: set(line.strip().split("-")[1].split(",")) for line in manual
    }

    light_map = raw_light_map.copy()

    for light, connections in raw_light_map.items():
      for connection in connections:
        if connection not in light_map:
          light_map.update({connection: {light}})
        elif light not in light_map[connection]:
          light_map[connection].add(light)

    return cls(light_map, {})

  def neighbors(self, light) -> set[str]:
    return self.light_map[light]

  def labelled_neighbors(self, light: str) -> set[str]:
    return {neighbor for neighbor in self.light_map[light] if neighbor in self.grid}

  def unlabelled_neighbors(self, light: str) -> set[str]:
    return {neighbor for neighbor in self.light_map[light] if neighbor not in self.grid}

  def row(self, row: int) -> dict[str, Point[int]]:
    return {k: v for k, v in self.grid.items() if v.y == row}

  def assign_light_coords(self):
    corner = None

    # Find any one corner on the outermost ring
    for light, connections in self.light_map.items():
      if len(connections) == 2:
        corner = light
        break

    assert corner is not None  # Little treat for the type checker

    x = 0
    y = 0

    # construct the first row
    light = corner

    while x < self.grid_side_length:
      self.grid.update({light: Point(x, y)})
      x += 1

      neighbors = {
        a
        for a in self.unlabelled_neighbors(light)
        if len(self.unlabelled_neighbors(a)) < 3
      }

      if len(neighbors) == 0:
        break

      # Prefer a next cell with 4 neighbors if we're at the row start
      # TODO: Don't know if we need this?
      if light == corner:
        center_cells = {a for a in neighbors if len(self.neighbors(a)) == 4}

        if len(center_cells) > 0:
          light = center_cells.pop()
          continue

        light = neighbors.pop()
        continue

      # Prefer a cell with 2 unlabelled edges, then 1, then 0
      for neighbor in neighbors:
        if len(self.unlabelled_neighbors(neighbor)) == 2:
          light = neighbor
          continue

      light = neighbors.pop()

    # Now walk the first row again, and the single unlabelled edge is (x, y+1)
    while len(self.unlabelled_neighbors(corner)) != 0:
      row = self.row(self.grid[corner].y)

      last = corner

      for light, point in row.items():
        last_one = self.unlabelled_neighbors(light).pop()
        self.grid.update({last_one: Point(point.x, point.y + 1)})
        last = last_one

      corner = last

  def rotate_90_clockwise(self):
    for key in self.grid:
      old_pos = self.grid[key]
      new_pos = Point(old_pos.y, -old_pos.x)
      self.grid[key].x = new_pos.x
      self.grid[key].y = new_pos.y

  def reflect_grid(self):
    for key in self.grid:
      old_pos = self.grid[key]
      new_pos = Point(old_pos.x, -old_pos.y)
      self.grid[key].x = new_pos.x
      self.grid[key].y = new_pos.y


script_dir = Path(__file__).parent

with open(script_dir / "input.txt") as f:
  lights = Lights.from_manual(f.readlines())

lights.assign_light_coords()

target_1 = Point(47, 30)
target_2 = Point(29, 59)
target_3 = Point(56, 35)

print(lights.grid["1"])
print(lights.grid["2"])
print(lights.grid["3"])

rotate_count = 0

while Vector.from_points(lights.grid["1"], target_1) != Vector.from_points(
  lights.grid["2"], target_2
):
  if rotate_count == 4:
    rotate_count = 0
    lights.reflect_grid()
    continue

  lights.rotate_90_clockwise()
  rotate_count += 1

transform = Vector.from_points(lights.grid["1"], target_1)
print(f"Found vector: {transform}")

print(lights.grid["2026"].from_transform(transform))
