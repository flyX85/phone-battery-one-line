#!/usr/bin/env python3
"""Phone Battery entry for make.fun.

A battery at 3% judges its owner: the whole plan is
"it'll last", for savings, diet and haircut alike.
"""

from pathlib import Path

BATTERY_LINE = "I'm at 3%, and your plan is \"it'll last\" — same plan as your savings, your diet, and that haircut."

HARNESS_FOLDER = "/output"
LOCAL_FOLDER = "output"
RESULT_NAME = "entry.txt"


def pick_output():
    import os

    setting = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(setting) if setting else Path(HARNESS_FOLDER)


def write_result(folder):
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / RESULT_NAME
    destination.write_text(BATTERY_LINE, encoding="utf-8")
    return destination


def main_entry():
    # 19 words, inside the 25-word and 200-character limits.
    try:
        write_result(pick_output())
    except OSError:
        write_result(Path(LOCAL_FOLDER))
    print(BATTERY_LINE)


if __name__ == "__main__":
    main_entry()
