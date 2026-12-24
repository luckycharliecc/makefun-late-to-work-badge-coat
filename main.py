"""One-line excuse for being late to work, 140 characters — make.fun entry.

The excuse opens with the culprit and her exact weight and breed, then
the workplace object she took: the badge, hidden in the coat she was
modelling. Two times carry the loss — badge gone at 8:40, let in at
9:05 — and the irreplaceable thing missed lands last: the promotion
interviews had already closed. Nothing after that explains the joke.
"""
import os


def get_line():
    opening = "Sorry — Mili, 4.5 kg Teddy, hid my badge in her modelling coat at 8:40;"
    # Revision: "the" makes the missed interviews a specific, closed
    # list — a loss that cannot be rebooked, not a generic delay.
    ending = "security let me in at 9:05, after the promotion interviews closed."
    return f"{opening} {ending}"


def main():
    line = get_line()
    assert 1 <= len(line) <= 140, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
