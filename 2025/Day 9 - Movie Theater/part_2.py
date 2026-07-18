from pathlib import Path
from dataclasses import dataclass
from typing import Self, List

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
class Edge:
    p0: Point
    p1: Point

    def dx(self) -> int:
        return abs(self.p0.x - self.p1.x)

    def dy(self) -> int:
        return abs(self.p0.y - self.p1.y)


@dataclass
class Rect:
    upper_left: Point
    lower_right: Point

    @classmethod
    def from_points(cls, a: Point, b: Point) -> Self:
        return cls(*a.normalize_pair(b))

    def dimensions(self) -> tuple[int, int]:
        return (
            1 + self.lower_right.x - self.upper_left.x,
            1 + self.lower_right.y - self.upper_left.y,
        )

    def area(self) -> int:
        width, height = self.dimensions()
        return width * height

    def center_point(self) -> Point:
        dx = (self.lower_right.x - self.upper_left.x) // 2
        dy = (self.lower_right.y - self.upper_left.y) // 2

        return Point(self.upper_left.x + dx, self.upper_left.y + dy)

    def is_valid_rectangle(
        self, map: list[str], horizontal_edges: List[Edge], vertical_edges: List[Edge]
    ) -> bool:

        left = self.upper_left.x
        top = self.upper_left.y
        right = self.lower_right.x
        bottom = self.lower_right.y

        # NOTE: Because y is inverted, bottom has the greater y coordinate

        for edge in vertical_edges:
            min_x = min(edge.p0.x, edge.p1.x)
            min_y = min(edge.p0.y, edge.p1.y)
            max_x = max(edge.p0.x, edge.p1.x)
            max_y = max(edge.p0.y, edge.p1.y)

            if left < edge.p0.x < right and top < max_y and bottom > min_y:
                return False

        for edge in horizontal_edges:
            min_x = min(edge.p0.x, edge.p1.x)
            min_y = min(edge.p0.y, edge.p1.y)
            max_x = max(edge.p0.x, edge.p1.x)
            max_y = max(edge.p0.y, edge.p1.y)

            if top < edge.p0.y < bottom and left < max_x and right > min_x:
                return False

        """
        No edges cut through this rect, but what if the rect is entiely outside?
        
        Assuming grid:
        ............
        .......#XXX#
        .......X...X
        ..#XXXX#...X
        ..X........X
        ..#XXXXXX#.X
        .........X.X
        .........#X#

        Let's say we have region:
        ............
        .......#XXX#
        .......X...X
        ..#XXXX#...X
        ..X........X
        ..#XXXXXX#.X
        ..|      X.X
        ..+------#X#

        This box doesn't have any edges cutting through it, but it's outside the polygon!
        To solve this, we need to pick a point inside the rectangle and project a ray to the edge of
        the grid in all 4 directions. If any ray reaches the edge of the grid without encountering the polygon,
        then it's outside
        """

        # Picking a corner of the rectangle to be easy
        sample_point = rect.center_point()

        # Project horizontally
        row = map[sample_point.y]

        # Looking right
        if not any(cell in ["#", "X"] for cell in row[: sample_point.x]):
            return False

        # Looking left
        if not any(cell in ["#", "X"] for cell in row[sample_point.x + 1 :]):
            return False

        # TODO: Implement vertical check

        return True


greatest_rect = None
coords: list[Point] = []
horizontal_edges: list[Edge] = []
vertical_edges: list[Edge] = []

with open(script_dir / "input.txt") as f:
    for line in f.readlines():
        coords.append(Point(*(int(coord) for coord in line.split(","))))


map = []
last_placed_point = None

x = max([point.x for point in coords]) + 1
y = max([point.y for point in coords]) + 1

map = ["." * x] * y


# Fill in the map with the polygon outline
# Cheap way to get the wrap-around is to reprocess the first point again
for coord in [*coords, coords[0]]:
    # If there was a prior point, fill a line between that one and the new one
    if last_placed_point is not None:
        edge = Edge(last_placed_point, coord)

        # Vertical edge
        if last_placed_point.x == coord.x:
            vertical_edges.append(edge)

        # Horizontal edge
        if last_placed_point.y == coord.y:
            horizontal_edges.append(edge)

        min_x = min(edge.p0.x, edge.p1.x)
        min_y = min(edge.p0.y, edge.p1.y)

        for i in range(edge.dy() + 1):
            for j in range(edge.dx() + 1):
                row = map[min_y + i]
                offset = min_x + j

                if map[min_y + i][offset] == "#":
                    continue

                map[min_y + i] = row[:offset] + "X" + row[offset + 1 :]

    map[coord.y] = map[coord.y][: coord.x] + "#" + map[coord.y][coord.x + 1 :]
    last_placed_point = coord

total_rects: list[Rect] = []

# Propose new rectangles from the coordinate list
for i in range(len(coords)):
    for j in range(i):
        if i == j:  # Rect can't have both corners equal
            continue

        total_rects.append(Rect.from_points(coords[i], coords[j]))

# Calculate ALL possible rectangles, sort them by area,
# and start traversing from the largest to the smallest rectangle
# and validate. The first valid rectange we find is the largest valid rectangle
total_rects.sort(reverse=True, key=lambda r: r.area())

for i, rect in enumerate(total_rects):
    print(f"Attempting to validate rect {i}...")

    if rect.is_valid_rectangle(map, horizontal_edges, vertical_edges):
        print(f"Largest rect is: {rect} with area: {rect.area()} units^2")
        greatest_rect = rect
        break


if SHOW_WORK and greatest_rect is not None:
    with open("rendered_polygon.txt", "w") as f:
        f.write("\n".join(map))

    dx = 1 + greatest_rect.lower_right.x - greatest_rect.upper_left.x
    dy = 1 + greatest_rect.lower_right.y - greatest_rect.upper_left.y

    for i in range(dy):
        for j in range(dx):
            row = map[greatest_rect.upper_left.y + i]
            offset = greatest_rect.upper_left.x + j

            map[greatest_rect.upper_left.y + i] = row[:offset] + "O" + row[offset + 1 :]

    with open("rendered_solution.txt", "w") as f:
        f.write("\n".join(map))


""" 
Don't like this, as it isn't completely bulletproof, it just happens to work for this input.

In the future, I want to rewrite this to use the following facts:
1. There is ONLY one polygon, and it is closed
2. The points are defined in clockwise order

We can instead propose a rectangle and cast a ray in any direction.

If the ray hits no edge:
  Then the point exists outside the polygon, and the rectangle is invalid

If the ray hits an edge:
  Is the edge directed clockwise or counterclockwise?

  Clockwise:
    The ray reached the edge from within the polygon, and therefore the rectangle is in bounds

  Counterclockwise:
    The ray reached the edge from outside the polygon, and therefore the rectangle is out of bounds


Doing this ray check after checking that no edges intersect with the rectangle would be the ideal (and performant) solution
"""
