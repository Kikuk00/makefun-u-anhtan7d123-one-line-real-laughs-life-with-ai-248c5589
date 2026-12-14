"""An assistant can know every fact and still miss the moment.

Calendar, coffee, blood type: the database is complete.
What remains is judgment, arriving quietly in the small
hours as one perfectly timed question.
"""

import os

LINE = "My AI knows my calendar, coffee order, and blood type, but at 2:13 a.m. it still asked, 'Sure you want to send that text to Sara?'"


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    # Knowing everything is easy; knowing when to ask is the trick.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
