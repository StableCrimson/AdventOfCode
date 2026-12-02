from pathlib import Path

script_dir = Path(__file__).parent

with open(script_dir / "input.txt") as f:
  program = list(f.read().strip())

waypoints = list("roygbv")
current_waypoint_idx = 0
steps = 0

for next_waypoint in program:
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
