import sys
from abc import ABC
from dataclasses import dataclass
from pathlib import Path
from typing import Self

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from utils import Matrix, Point, Vector

script_dir = Path(__file__).parent


@dataclass
class Relationship(ABC):
  pass


@dataclass
class Between(Relationship):
  """A is between B and C"""

  a: str
  b: str
  c: str


@dataclass
class RelativeTo(Relationship):
  """A is X,Y from B"""

  a: str
  b: str
  transform: Vector[int]


@dataclass
class At(Relationship):
  """A is at X,Y"""

  a: str
  at: Point[int]


@dataclass
class Relationships:
  relations: list[Relationship]

  @classmethod
  def from_instructions(cls, instructions: list[str]) -> Self:

    inst = cls([])

    for instruction in instructions:
      # A is at X,Y
      if "is at" in instruction:
        a, loc = instruction.split(" is at ")
        x, y = loc.split(",")
        loc = Point(int(x), int(y))
        inst.relations.append(At(a, loc))
        continue

      if "from" in instruction:
        a, rest = instruction.split(" is ")
        vec, b = rest.split(" from ")

        x, y = vec.split(",")
        transform = Vector(int(x), int(y))

        inst.relations.append(RelativeTo(a, b, transform))
        continue

      if "between" in instruction:
        a, rest = instruction.split(" is between ")
        b, c = rest.split(" and ")
        inst.relations.append(Between(a, b, c))
        continue

    return inst


with open(script_dir / "input.txt") as f:
  instructions = [line.strip() for line in f]
  point_map: dict[str, int] = {}
  relations = Relationships.from_instructions(instructions)

  def register_point(point: str):
    if point not in point_map:
      point_map.update({point: len(point_map.keys())})

  def get_point(point: str) -> int:
    if point not in point_map:
      point_map.update({point: len(point_map.keys())})
    return point_map[point]

  for relation in relations.relations:
    if isinstance(relation, At):
      register_point(relation.a)
    elif isinstance(relation, Between):
      register_point(relation.a)
      register_point(relation.b)
      register_point(relation.c)
    elif isinstance(relation, RelativeTo):
      register_point(relation.a)
      register_point(relation.b)

  cols = len(point_map)
  rows = len(instructions)
  mat = Matrix.empty(rows, cols)
  points = Matrix.empty(rows, 2)

  for i, relation in enumerate(relations.relations):
    if isinstance(relation, At):
      a = get_point(relation.a)
      mat[i][a] += 1
      points[i][0] = float(relation.at.x)
      points[i][1] = float(relation.at.y)
    elif isinstance(relation, Between):
      a = get_point(relation.a)
      b = get_point(relation.b)
      c = get_point(relation.c)
      mat[i][a] += 2
      mat[i][b] -= 1
      mat[i][c] -= 1
    elif isinstance(relation, RelativeTo):
      a = get_point(relation.a)
      b = get_point(relation.b)
      mat[i][a] += 1
      mat[i][b] -= 1
      points[i][0] = float(relation.transform.x)
      points[i][1] = float(relation.transform.y)

resolved_points = mat.gaussian_elimination(points)
print(resolved_points[point_map["X"]])
