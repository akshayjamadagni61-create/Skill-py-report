"""Q2: Robot Power Equalization.

The total of |p - x| is minimised when x is the median of the array.
Time complexity O(n log n) for sorting.
"""
import sys


def equalize(power):
    power = sorted(power)
    median = power[len(power) // 2]
    return sum(abs(p - median) for p in power)


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    print(equalize(list(map(int, data[1:1 + n]))))


if __name__ == "__main__":
    main()
