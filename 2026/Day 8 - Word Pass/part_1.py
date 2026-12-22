from pathlib import Path

script_dir = Path(__file__).parent

with open(script_dir / "input.txt") as f:
  seed, start, length = [line.strip().split(": ")[1] for line in f]

print(seed, start, length)

password = seed
start = int(start)
length = int(length)
steps = 1  # Steps is 1-based

while len(password) < length + start:
  password += password[steps - 1 : (steps * 2) - 1][::-1]
  steps += 1

print(password[start - 1 : start + length - 1])
