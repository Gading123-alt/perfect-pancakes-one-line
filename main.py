"""Emit the one-line pancake recipe as entry.txt.

Built around one trick: whip the egg white stiff and fold it in last,
after the batter rests, so the lift reaches the pan intact.
"""

import os

RECIPE = (
    "Mix 180g flour, 2tsp baking powder, 1/2tsp each soda+salt, sugar; "
    "stir 240ml buttermilk, 1 yolk, 30g melted butter till lumpy, "
    "rest 10min, fold stiff egg white, fry 190C till bubbles pop, flip 60s."
)


def main() -> None:
    # The grader sets MAKEFUN_OUTPUT_DIR; /output is the documented fallback.
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
