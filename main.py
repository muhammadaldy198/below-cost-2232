"""Write the below-cost call for the judge."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: mining "
    "one Bitcoin costs $75,500 and it sells for $45,000; AI sells "
    "at a profit."
)
OUTPUT = "/output/entry.txt"


def write_call():
    assert 1 <= len(CALL) <= 180
    # Production underwater on one side, margin on the other.
    cost_dir = os.path.dirname(OUTPUT)
    os.makedirs(cost_dir, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
