"""Reusable helpers for Advent of Code solutions."""

from __future__ import annotations

import math
from copy import deepcopy
from dataclasses import dataclass
from typing import Self


def tri(n: float) -> float:
  """Calulate the `n`th triangular number"""
  return (n * (n + 1)) / 2


def triangular_root(x: int) -> float:
  return (-1 + math.sqrt(1 + (8 * x))) / 2


@dataclass
class Grid[T]:
  _data: list[list[T]]

  @property
  def columns(self) -> int:
    return len(self._data[0])

  @property
  def rows(self) -> int:
    return len(self)

  def __init__(self, data: list[list[T]]):

    self._data = []
    last_len = -1

    for row in data:
      if last_len == -1:
        last_len = len(row)

      if len(row) != last_len:
        raise ValueError("cannot construct grid where rows are not all the same width")

      self._data.append([x for x in row])

  def __getitem__(self, key):
    if isinstance(key, int):
      return self._data[key]

    return NotImplemented

  def __setitem__(self, key, value):
    if isinstance(key, int):
      self._data[key] = value.copy()
    elif isinstance(key, Point):
      self._data[key.y][key.x] = value
    else:
      return NotImplemented

  def __len__(self):
    return len(self._data)

  def in_bounds(self, x: int, y: int) -> bool:
    if x >= self.columns or x < 0:
      return False

    return y < self.rows and y >= 0


@dataclass
class Vector[T: (int, float)]:
  x: T
  y: T

  def __mul__(self, other):
    if isinstance(other, (int, float)):
      return Vector(self.x * other, self.y * other)

    return NotImplemented

  def __rmul__(self, other):
    return self.__mul__(other)

  def __add__(self, other: Self) -> Vector[T]:
    return Vector(self.x + other.x, self.y + other.y)

  def __sub__(self, other: Self) -> Vector[T]:
    return Vector(self.x - other.x, self.y - other.y)

  def __neg__(self):
    return Vector(-self.x, -self.y)

  def __str__(self) -> str:
    return f"[{self.x}, {self.y}]"

  def rotate_90_clockwise(self) -> Vector[T]:
    return Vector(self.y, -self.x)

  @classmethod
  def from_points(cls, a: Point[T], b: Point[T]) -> Self:
    return cls(b.x - a.x, b.y - a.y)


@dataclass
class Point[T: (int, float)]:
  x: T
  y: T

  def distance(self, other: Self) -> float:
    return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)

  def in_grid_bounds(self: Point[int], grid: Grid) -> bool:
    return grid.in_bounds(self.x, self.y)

  def from_transform(self, vec: Vector[T]) -> Point[T]:
    return Point(self.x + vec.x, self.y + vec.y)

  def midpoint(self, other: Self) -> Point[int]:
    dx = (other.x - self.x) / 2
    dy = (other.y - self.y) / 2
    return Point(int(self.x + dx), int(self.y + dy))

  def normalize_pair(self, other: Self):
    """
    Given 2 points, inscribe a rectangle with them and return the
    bottom left and top right corners.
    """
    return Point(min(self.x, other.x), min(self.y, other.y)), Point(
      max(self.x, other.x), max(self.y, other.y)
    )

  def __str__(self) -> str:
    return f"({self.x}, {self.y})"

  def __iter__(self):
    yield self.x
    yield self.y


class Matrix:
  _data: list[list[float]]

  def __init__(self, data: list[list[float]]):
    self._data = [[float(x) for x in row] for row in data]

  def __getitem__(self, key):
    return self._data[key]

  def __setitem__(self, key, value):
    self._data[key] = value.copy()

  def __len__(self):
    return len(self._data)

  def __str__(self) -> str:

    longest = 0

    for row in self:
      for val in row:
        longest = max(longest, len(str(val)))

    return "\n".join(
      [
        "  ".join([f"{val}".rjust(longest) for val in row]).strip()
        for row in self._data
      ]
    )

  @classmethod
  def empty(cls, m: int, n: int) -> Self:
    """Create an empty matrix of `m` rows and `n` columns"""
    return cls([[0] * n for _ in range(m)])

  @property
  def m(self) -> int:
    return len(self._data)

  @property
  def n(self) -> int:
    if self.m == 0:
      return 0

    return len(self[0])

  @property
  def rows(self) -> int:
    return self.m

  @property
  def cols(self) -> int:
    return self.n

  @classmethod
  def augmented(cls, a: Self, b: Self) -> Self:
    if b.m != a.m:
      raise ValueError(
        f"Cannot augment matrix A with {a.m} rows with matrix B with {b.m} rows"
      )

    return cls([a[i] + b[i] for i in range(a.m)])

  # TODO: Make not bad
  def gaussian_elimination(self, b: Self):

    augmented = Matrix.augmented(self, b)
    solution = Matrix.empty(b.m, b.n)

    # Convert to row-echelon form
    ref = augmented.row_echelon_form()

    # Back substitute
    # TODO: This really only assumes there's one term in the row :(
    for m in range(ref.m - 1, -1, -1):
      for n in range(self.n):
        if ref[m][n] != 0:
          solution[m][0] = ref[m][-2] / ref[m][n]
          solution[m][1] = ref[m][-1] / ref[m][n]
          break
    return solution

  # TODO: Make not bad
  def row_echelon_form(self):
    lead = 0
    ref = deepcopy(self)

    for r in range(self.m):
      if lead >= self.n:
        return ref
      i = r
      while ref[i][lead] == 0:
        i += 1
        if i == self.m:
          i = r
          lead += 1
          if self.n == lead:
            return ref
      # Swap rows
      ref[i], ref[r] = ref[r], ref[i]
      # Eliminate below
      lv = ref[r][lead]
      for i in range(self.m):
        if i != r:
          iv = ref[i][lead]
          for j in range(self.n):
            ref[i][j] -= iv * ref[r][j] / lv
      lead += 1
    return ref
