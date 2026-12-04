from pathlib import Path

script_dir = Path(__file__).parent

with open(script_dir / "input.txt") as f:
  barcodes = [line.strip() for line in f]


def try_resolve_pattern(pattern: str, barcode: str) -> str | None:

  allowed_values = {}

  for i, ins in enumerate(pattern):
    if ins != "?":
      allowed_values.update({f"{i}": ins})

  for i, element in enumerate(barcode):
    ins_index = i % len(pattern)
    allowed = allowed_values.get(f"{ins_index}")

    # Literal element, wildcard in the pattern, resolve wildcard as this literal
    if element != "?" and allowed is None:
      allowed_values.update({f"{ins_index}": element})
      continue

    # Literal element doesn't match the allowed values,
    # this pattern cannot represent the barcode
    if element != "?" and element != allowed:
      return None

  return "".join([allowed_values.get(f"{i}", "?") for i in range(len(pattern))])


total = 0

for barcode in barcodes:
  for i in range(len(barcode)):
    raw_pattern = barcode[: i + 1]  # +1 because end exclusive
    pattern = try_resolve_pattern(raw_pattern, barcode)

    if pattern is not None:
      total += len(pattern)
      break


print(total)
