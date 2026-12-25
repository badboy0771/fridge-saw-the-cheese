"""The Fridge Saw the Cheese.

One-line world prediction for 2030 for make.fun's
"Funniest One-Line World Prediction for 2030" bounty.

Design notes, from the published judge brief (eerily
plausible first, then wit, quotability, originality):
- the prediction is an ordinary domestic detail, not
  flying cars: a smart fridge that already sees the
  2 a.m. cheese, already reorders groceries, and by
  2030 quietly closes the loop on the dentist visit
  its owner keeps postponing;
- the comedy is the fridge's discretion: it says
  nothing about the cheese, enables it, and only
  then acts like the responsible adult in the house;
- "avoiding since 2027" makes it eerily specific —
  three years of avoidance is exactly how long a
  real person dodges a dentist, and exactly the
  kind of history a connected appliance would know;
- it dodges the generic 2030 jokes: no robots
  taking jobs, no AI overlords, no subscriptions
  for breathing — just one appliance, one snack,
  and one appointment nobody wanted booked.
"""

import os

LINE = (
    "In 2030, my fridge will watch me eat cheese at "
    "2 a.m., silently order more, and book the dentist "
    "I've been avoiding since 2027."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def write_entry(path: str = OUTPUT_PATH) -> None:
    """Write the prediction to the gate's output file.

    The line is written directly to its final path (never a
    temp file) and chmodded 0644, so the grader, running as
    a different user, can always read it.
    """
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


def main() -> None:
    """Validate the line against the gate, then write it."""
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE
    assert LINE.strip()
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
