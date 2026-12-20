"""What the Fridge Grumbles at 2 AM - entry program.

Writes one complaint of at most 139 characters, in a refrigerator's
own voice at 2 AM, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
and prints it. The line was picked from an 18-candidate pool across
six premise clusters (counted opening with executed revenge, note to
family, appliance labor, expired-food witness, freezer rivalry, door
grievance); five finalists are committed as successive revisions,
champion last. This revision: 3 of 5, note to Mom, cheese fistful.
"""

import os

LINE = "Note to Mom: Dad raids me at 2 AM, eats the shredded cheese by fistful, then whispers 'we never speak of this' to a fridge."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
