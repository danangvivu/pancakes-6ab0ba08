"""One-line recipe for the perfect pancakes (make.fun entry).

The line carries every element the judge brief asks for: the flour-to-liquid
ratio (250g:300ml, 5:6), leavening (baking powder plus soda against the
buttermilk's acid), a 10-minute rest, pan heat (190°C), the bubble flip cue,
and one trick: rest the batter first, then fold in the whipped egg white so
the lift is added after the rest instead of being lost during it.
"""

import os

ENTRY = (
    "Whisk 250g flour into 300ml buttermilk (5:6) with 2 tsp baking powder, "
    "½ tsp soda, salt, 1 yolk; rest 10 min, fold in whipped white, fry "
    "ladles in butter at 190°C till bubbles pop open, flip once."
)


REQUIRED = ("250g flour", "300ml buttermilk", "baking powder", "soda",
            "rest 10 min", "190°C", "bubbles pop open", "whipped white")


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    for element in REQUIRED:  # ratio, leavening, rest, heat, cue, trick
        assert element in ENTRY, element
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
