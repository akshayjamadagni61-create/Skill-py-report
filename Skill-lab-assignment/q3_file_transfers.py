"""Q3: Non-Overlapping File Transfers.

Two transfers conflict when c <= b + 1, so treat each interval [a, b] as the
closed range [a, b + 1]. The minimum number of schedules equals the maximum
number of such ranges that overlap at one point (sweep line).
Time complexity O(n log n).
"""
import sys


def min_schedules(intervals):
    events = []
    for a, b in intervals:
        events.append((a, 1))       # transfer begins
        events.append((b + 2, -1))  # range [a, b+1] is free from b+2
    events.sort()                   # at equal time, -1 (end) comes first
    cur = best = 0
    for _, d in events:
        cur += d
        best = max(best, cur)
    return best


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    vals = list(map(int, data[2:2 + 2 * n]))
    intervals = [(vals[i], vals[i + 1]) for i in range(0, 2 * n, 2)]
    print(min_schedules(intervals))


if __name__ == "__main__":
    main()
