from dataclasses import dataclass
from pathlib import Path

script_dir = Path(__file__).parent


@dataclass
class Microwave:
  buttons: list[str]
  history: set[str]
  worklist: list[str]
  display: str

  def __init__(self, buttons):
    self.buttons = buttons
    self.history = set()
    self.worklist = ["0"]
    self.display = "0"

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

  def find_unique_numbers(self):

    while len(self.worklist) != 0:
      item = self.worklist.pop()

      for button in self.buttons:
        self.display = item
        self.press_button(button)

        # Is the number short enough, and have we not already recorded it?
        if len(self.display) <= 4 and self.display not in self.history:
          self.worklist.append(self.display)

      self.history.add(item)


with open(script_dir / "input.txt") as f:
  buttons = f.read().strip().split()

microwave = Microwave(buttons)

print(buttons)
microwave.find_unique_numbers()
print(sum([int(num) for num in microwave.history]))
