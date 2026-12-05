from pathlib import Path

script_dir = Path(__file__).parent

with open(script_dir / "input.txt") as f:
  barcodes = [line.strip() for line in f]


def try_resolve_pattern(pattern: str, barcode: str) -> str | None:

  resolved_values = list(pattern)

  for i, ins in enumerate(pattern):
    if ins != "?":
      resolved_values[i] = ins

  for i, element in enumerate(barcode):
    ins_index = i % len(pattern)

    # No new information we can gain from the barcode here
    if element == "?":
      continue

    # Literal element, wildcard in the pattern, resolve wildcard as this literal
    if resolved_values[ins_index] == "?":
      resolved_values[ins_index] = element
      continue

    # Literal element doesn't match the allowed values,
    # this pattern cannot represent the barcode
    if element != resolved_values[ins_index]:
      return None

  return "".join(resolved_values)


total = 0

for barcode in barcodes:
  for i in range(len(barcode)):
    raw_pattern = barcode[: i + 1]  # +1 because end exclusive
    pattern = try_resolve_pattern(raw_pattern, barcode)

    if pattern is not None:
      total += len(pattern)
      break


print(total)
