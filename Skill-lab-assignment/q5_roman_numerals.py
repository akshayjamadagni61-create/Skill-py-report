"""Q5: Integer to Roman numeral conversion (greedy over the value table)."""
import sys

TABLE = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"),
    (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"),
    (5, "V"), (4, "IV"), (1, "I"),
]


def to_roman(num):
    out = []
    for value, sym in TABLE:
        while num >= value:
            out.append(sym)
            num -= value
    return "".join(out)


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    for x in data[1:1 + n]:
        print(to_roman(int(x)))


if __name__ == "__main__":
    main()
