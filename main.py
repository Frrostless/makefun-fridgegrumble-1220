"""What the Fridge Grumbles at 2 AM - entry program.

Writes one complaint of at most 139 characters, in a refrigerator's
own voice at 2 AM, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
and prints it. The line was picked from an 18-candidate pool across
six premise clusters (counted opening with executed revenge, note to
family, appliance labor, expired-food witness, freezer rivalry, door
grievance); five finalists are committed as successive revisions,
champion last. This revision: 4 of 5, fifth stare-down, frozen oat milk.
"""

import os

LINE = "That's the fifth 2 AM stare-down this week, so I froze your oat milk solid and hid the good cheese behind the baking soda."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
