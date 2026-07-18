from pathlib import Path
from dataclasses import dataclass
from typing import Self, List
import math

script_dir = Path(__file__).parent


@dataclass
class Box:
    x: int
    y: int
    z: int
    id: int
    circuit: int | None = None

    def dist(self, other: Self) -> float:
        dx = self.x - other.x
        dy = self.y - other.y
        dz = self.z - other.z

        return math.sqrt((dx**2) + (dy**2) + dz**2)


@dataclass
class DistRecord:
    box_a_id: int
    box_b_id: int
    dist: float


@dataclass
class CircuitMap:
    """
    Circuits are formatted as:
    circuit[X] = [ A, B, C ]

    Where X is the circuit ID, and A, B, and C are the
    indices of the electrical boxes
    """

    circuit: List[List[int]]

    def __init__(self):
        self.circuit = []

    def _create_new_circuit(self) -> int:
        new_id = len(self.circuit)
        self.circuit.append([])
        return new_id

    def _add_to_circuit(self, box: Box, circuit_id: int):
        self.circuit[circuit_id].append(box.id)
        box.circuit = circuit_id

    def add_to_new_circuit(self, box: Box):
        new_circuit_id = self._create_new_circuit()
        self._add_to_circuit(box, new_circuit_id)

    def _merge_circuits(self, a_id: int, b_id: int):
        original_circuit_len = len(self.circuit[a_id])
        self.circuit[a_id].extend(self.circuit[b_id])

        # All devices added to the network must have their circuit IDs updated
        for box_id in self.circuit[a_id][original_circuit_len:]:
            boxes[box_id].circuit = a_id

        # Now swap the last network in for B and renumber the device circuits
        if b_id == len(self.circuit) - 1:
            self.circuit.pop()
            return

        self.circuit[b_id] = self.circuit.pop()

        for box_id in self.circuit[b_id]:
            boxes[box_id].circuit = b_id

    def get_unifying_junction(
        self, connections: List[DistRecord], boxes: List[Box]
    ) -> DistRecord | None:
        """
        Joins pairs from closest to furthest until one single network is formed.
        Returns the IDs of the two boxes who created the single network when joined.
        """

        self.circuit.clear()
        last_connection = None

        for connection in connections:
            box_a = boxes[connection.box_a_id]
            box_b = boxes[connection.box_b_id]

            # If neither are in a circuit, create a new circuit
            if box_a.circuit is None and box_b.circuit is None:
                new_circuit_id = self._create_new_circuit()
                box_a.circuit = new_circuit_id
                box_b.circuit = new_circuit_id
                self._add_to_circuit(box_a, new_circuit_id)
                self._add_to_circuit(box_b, new_circuit_id)
                last_connection = connection
                continue

            # If one of the devices is in a circuit but the other one isn't, add it
            if box_a.circuit is not None and box_b.circuit is None:
                box_b.circuit = box_a.circuit
                self._add_to_circuit(box_b, box_a.circuit)
                last_connection = connection
                continue

            if box_a.circuit is None and box_b.circuit is not None:
                box_a.circuit = box_b.circuit
                self._add_to_circuit(box_a, box_b.circuit)
                last_connection = connection
                continue

            # If both boxes are on the same circuit, no connection is made
            if box_a.circuit == box_b.circuit:
                continue

            # If the boxes are on different circuits, merge the circuits instead
            # NOTE: Check is just for the type checker. The 2 boxes will always be
            # on a circuit if we reach this check
            if box_a.circuit is not None and box_b.circuit is not None:
                self._merge_circuits(box_a.circuit, box_b.circuit)
                last_connection = connection
                continue

        return last_connection


@dataclass
class DistanceMap:
    map: dict[int, dict[int, int]]
    records: List[DistRecord]

    def __init__(self):

        # TODO: Could be a nested array instead
        self.map = {}
        self.records = []

    def _try_insert_record(self, record: DistRecord) -> bool:

        if self.map.get(record.box_b_id, {}).get(record.box_a_id) is not None:
            return False

        if self.map.get(record.box_a_id) is None:
            self.map[record.box_a_id] = {}

        self.map[record.box_a_id][record.box_b_id] = len(self.records)
        self.records.append(record)
        return True

    def _is_distance_measured(self, box_a_id: int, box_b_id: int) -> bool:
        if self.map.get(box_a_id, {}).get(box_b_id) is not None:
            return True

        if self.map.get(box_b_id, {}).get(box_a_id) is not None:
            return True

        return False

    def calc_distances(self, boxes: List[Box]):

        self.map.clear()
        self.records.clear()

        for i in range(len(boxes)):
            for j in range(i + 1):
                # Don't want to consider a box's distance from itself
                if i == j:
                    continue

                if not self._is_distance_measured(i, j):
                    self._try_insert_record(DistRecord(i, j, boxes[i].dist(boxes[j])))

        sorted_records = self.records.copy()
        sorted_records.sort(key=(lambda a: a.dist))
        return sorted_records


boxes: List[Box] = []
distances = DistanceMap()
product = 1

with open(script_dir / "input.txt") as f:
    for i, line in enumerate(f.readlines()):
        x, y, z = (int(coord) for coord in line.split(","))
        boxes.append(Box(x, y, z, i, None))

# Calculate the n closest pairs
pairs = distances.calc_distances(boxes)

# Take those pairs and construct a circuit of up to m connections
circuit_map = CircuitMap()
unifying_junction = circuit_map.get_unifying_junction(pairs, boxes)

if unifying_junction is not None:
    box_a = boxes[unifying_junction.box_a_id]
    box_b = boxes[unifying_junction.box_b_id]

    print(box_a, box_b)
    print(box_a.x * box_b.x)
