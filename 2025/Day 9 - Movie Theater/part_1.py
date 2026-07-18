from pathlib import Path
from dataclasses import dataclass
from typing import Self

script_dir = Path(__file__).parent

# NOTE: This should _only_ be used with the test data!
# The actual problem input is too large
SHOW_WORK = False


@dataclass
class Point:
    x: int
    y: int

    def normalize_pair(self, other: Self):
        return Point(min(self.x, other.x), min(self.y, other.y)), Point(
            max(self.x, other.x), max(self.y, other.y)
        )


@dataclass
class Rect:
    upper_left: Point
    lower_right: Point


greatest_area, greatest_rect = 0, None
coords: list[Point] = []

with open(script_dir / "test.txt") as f:
    for line in f.readlines():
        coords.append(Point(*(int(coord) for coord in line.split(","))))


map = []

if SHOW_WORK:
    x = max([point.x for point in coords]) + 1
    y = max([point.y for point in coords]) + 1

    map = ["." * x] * y

    for coord in coords:
        map[coord.y] = map[coord.y][: coord.x] + "#" + map[coord.y][coord.x + 1 :]

for i in range(len(coords)):
    for j in range(i):
        point_a, point_b = coords[i].normalize_pair(coords[j])

        area = (1 + point_b.x - point_a.x) * (1 + point_b.y - point_a.y)

        if area > greatest_area:
            greatest_area = area
            greatest_rect = Rect(point_a, point_b)

print(greatest_area)

if SHOW_WORK and greatest_rect is not None:
    dx = 1 + greatest_rect.lower_right.x - greatest_rect.upper_left.x
    dy = 1 + greatest_rect.lower_right.y - greatest_rect.upper_left.y

    for i in range(dy):
        for j in range(dx):
            row = map[greatest_rect.upper_left.y + i]
            offset = greatest_rect.upper_left.x + j

            map[greatest_rect.upper_left.y + i] = row[:offset] + "O" + row[offset + 1 :]

    for line in map:
        print(line)
