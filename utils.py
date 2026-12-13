"""Reusable helpers for Advent of Code solutions."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Self


@dataclass
class Vector[T: (int, float)]:
  x: T
  y: T

  def __add__(self, other: Self) -> Vector[T]:
    return Vector(self.x + other.x, self.y + other.y)

  def __sub__(self, other: Self) -> Vector[T]:
    return Vector(self.x - other.x, self.y - other.y)

  def __str__(self) -> str:
    return f"[{self.x}, {self.y}]"

  def reversed(self) -> Vector[T]:
    return Vector(-self.x, -self.y)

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

  # TODO
  def in_grid_bounds(self, grid: list[list[str]]) -> bool:
    if self.x < 0 or self.x >= len(grid[0]):
      return False

    return self.y >= 0 and self.y < len(grid)

  def from_transform(self, vec: Vector[T]) -> Point[T]:
    return Point(self.x + vec.x, self.y + vec.y)

  def midpoint(self, other: Self) -> Point[int]:
    dx = (other.x - self.x) / 2
    dy = (other.y - self.y) / 2
    return Point(int(self.x + dx), int(self.y + dy))

  def __str__(self) -> str:
    return f"({self.x}, {self.y})"
