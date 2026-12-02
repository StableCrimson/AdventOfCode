from collections import Counter
from pathlib import Path

script_dir = Path(__file__).parent

with open(script_dir / "input.txt") as f:
  program = list(f.read().strip())

waypoints = list("roygbv")
optimized_waypoint_sequence = list("rvbgyo")
current_waypoint_idx = 0
steps = 0

waypoint_counts = Counter(program)
optimized_program = []

"""
We can just place blocks of wawypoints without analyzing the program in-depth because,
given some starting waypoint x, we know that the longest next step would be back to itself.

So we can count how many times x appears in the program (n), and then place a block of length n
waypoint x's. When we run out, the next case scenario would be whichever waypoint is the second to last
in the sequence y, rinse and repeat while iterating over the waypoint sequence in reverse.
"""
for waypoint in optimized_waypoint_sequence:
  optimized_program.extend([waypoint] * waypoint_counts.get(waypoint, 0))

for next_waypoint in optimized_program:
  # Have to increment first because if we're at waypoint 'r' and our next one is 'r',
  # the while loop would never execute. We know that our next waypoint must also be at
  # least one step away
  current_waypoint_idx += 1
  current_waypoint_idx %= len(waypoints)
  steps += 1

  while waypoints[current_waypoint_idx] != next_waypoint:
    current_waypoint_idx += 1
    current_waypoint_idx %= len(waypoints)
    steps += 1

print(steps)
