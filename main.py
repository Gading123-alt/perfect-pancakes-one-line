"""Write the one-line pancake recipe to entry.txt.

The trick the line is built around: the egg white is whipped stiff and
folded in last, after the batter has rested, so the lift survives the pan.
"""

import os

ENTRY = (
    "Mix 180g flour, 2tsp baking powder, 1/2tsp each soda+salt, sugar; "
    "stir 240ml buttermilk, 1 yolk, 30g melted butter till lumpy, "
    "rest 10min, fold stiff egg white, fry 190C till bubbles pop, flip 60s."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
