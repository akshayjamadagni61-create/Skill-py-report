"""Q1: Substring Removal Game.

Alex wins if and only if the string contains at least one vowel.
 - Odd number of vowels: Alex removes the whole string and wins.
 - Even (>0) number of vowels: Alex removes a substring with exactly one
   vowel, leaving an odd count. Chris's moves remove an even number of
   vowels, so the count stays odd and Alex can finally remove everything.
 - No vowels: Alex has no move, so Chris wins.
"""
import sys


def winner(s):
    return "Alex" if any(c in "aeiou" for c in s) else "Chris"


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    for s in data[1:1 + n]:
        print(winner(s))


if __name__ == "__main__":
    main()
