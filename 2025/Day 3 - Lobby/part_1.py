from pathlib import Path

script_dir = Path(__file__).parent

with open(script_dir / "input.txt") as f:
  banks = [line.strip() for line in f]


def max_joltage(bank: str) -> int:
  """
  We need to find the largest 2-digit number in here that we can.

  The approach here is a follows:

  Suppose we have some bank of n battiers, and we need to find the largest possible number of m digits

  The first digit of the answer must be in the first n - (m - 1) batteries. Because worst-case scenario
  it is the second to last digit, leaving one digit in n remaining, which must be the second digit of the answer.

  If the first digit of the answer was the last battery in the bank, then there can be no second digit, because
  there's no batteries after it.

  The second digit must be within the window after the position of the first through the very last digit of
  the source number.

  Example

  Suppose we have bank:
  1234594648

  The bank has 10 battiers first digit of our answer must be within the first 9:

  1234594648
  ---------

  The largest digit in that window is 9, so now our second digit must be after that:

  1234594648
        ----

  We find an 8. So our answer is 98
  """

  biggest_digit = max(bank[:-1])  # Find the largest digit in the first n-1 digits
  _, rest = bank.split(biggest_digit, 1)
  second_biggest_digit = max(rest)

  max_joltage = int(biggest_digit + second_biggest_digit)
  return max_joltage


total = sum(max_joltage(bank) for bank in banks)
print(total)
