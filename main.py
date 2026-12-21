"""What the Fridge Grumbles at 2 AM - entry program.

Writes one complaint of at most 139 characters, in a refrigerator's
own voice at 2 AM, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
and prints it. The line was picked from an 18-candidate pool across
six premise clusters (counted opening with executed revenge, note to
family, appliance labor, expired-food witness, freezer rivalry, door
grievance); five finalists are committed as successive revisions,
champion last. Revision 6 is an orthogonal challenger picked from a
fresh 18-candidate pool across four clusters (health-food tribunal,
expired-food will and evidence, note to family exposing the raider,
strike negotiation), after revision 5 placed 531 of 4088 in round 1.
This revision: 6, note to Jess, soup levels as evidence.
"""

import os

LINE = "To Jess: Mark guards your soup all day, then at 2 AM eats half and tops it up with water. I have dates. I have levels."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
