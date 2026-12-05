from dataclasses import dataclass
from pathlib import Path

script_dir = Path(__file__).parent


@dataclass
class Microwave:
  buttons: list[str]
  display: str = "0"

  def press_button(self, button: str):
    button = button[1:-1]  # Remove brackets

    if button == "bksp":
      if self.display != "0":
        if len(self.display) == 1:
          self.display = "0"
        else:
          self.display = self.display[:-1]
      return

    if button == "oct":
      self.display = oct(int(self.display))[2:]
      return

    if button[0] == "/":
      divisor = int(button[1:])
      self.display = f"{int(self.display) // divisor}"
      return

    if button[0] == "*":
      factor = int(button[1:])
      self.display = f"{int(self.display) * factor}"
      return

    if "->" in button:
      a, b = button.split("->")
      self.display = self.display.replace(a, b)
      return

    if self.display == "0":
      self.display = button
    else:
      self.display = f"{self.display}{button}"

  def find_unique_numbers(
    self, max_depth: int, display: str = "0", depth: int = 0
  ) -> set[str]:

    nums = set()

    if depth >= max_depth:
      return nums

    for button in self.buttons:
      self.display = display
      self.press_button(button)
      nums.add(self.display)
      nums = nums.union(self.find_unique_numbers(max_depth, self.display, depth + 1))

    return nums


with open(script_dir / "input.txt") as f:
  buttons = f.read().strip().split()

microwave = Microwave(buttons)

print(buttons)
print(sum([int(num) for num in microwave.find_unique_numbers(3)]))
