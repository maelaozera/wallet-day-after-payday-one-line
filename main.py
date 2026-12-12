"""One honest line from a wallet, the day after payday."""

import os


def build_line():
    # Escalation: the rent and groceries were survivable;
    # the 1 a.m. delivery order was not.
    parts = [
        "Payday was yesterday: I survived $1,650 rent ",
        "and your $212 grocery run for 'just milk,' ",
        "but the $38.50 delivery wings at 1 a.m. finished me ",
        "— now I'm $2.25 in exact bus change.",
    ]
    return "".join(parts)


def main():
    line = build_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
