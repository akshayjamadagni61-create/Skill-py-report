"""Q4: Infected Conversations (findTime).

Simulation on a doubly linked list. Every second each infected thread that
has a left neighbour removes it (all kills are decided first, then applied).
Each round costs about as much as the number of removals, so the total work
is O(n).
"""
import sys


def find_time(conversation, infected):
    n = len(conversation)
    prev = list(range(-1, n - 1))
    nxt = list(range(1, n + 1))
    alive = [True] * n
    inf = [i for i, c in enumerate(conversation) if c == infected]
    seconds = 0
    while True:
        killed = [prev[i] for i in inf if prev[i] != -1]
        if not killed:
            return seconds
        seconds += 1
        for k in killed:
            alive[k] = False
            p, q = prev[k], nxt[k]
            if p != -1:
                nxt[p] = q
            if q < n:
                prev[q] = p
        inf = [i for i in inf if alive[i]]


def main():
    data = sys.stdin.read().split()
    if len(data) < 2:
        return
    print(find_time(data[0], data[1]))


if __name__ == "__main__":
    main()
