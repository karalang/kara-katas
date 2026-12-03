# LeetCode #3283 -- mirror of pawns.kara: knight distances by
# breadth-first search from every pawn and the start, then the game over
# the set of pawns taken and the pawn the knight stands on, Alice taking
# the longest and Bob the shortest, remembered in a table.
import sys
from collections import deque

sys.setrecursionlimit(10000)

STEPS = [(1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2)]


def knight_distances(x, y):
    distance = [-1] * 2500
    distance[x * 50 + y] = 0
    queue = deque([(x, y)])
    while queue:
        cx, cy = queue.popleft()
        for dx, dy in STEPS:
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < 50 and 0 <= ny < 50 and distance[nx * 50 + ny] < 0:
                distance[nx * 50 + ny] = distance[cx * 50 + cy] + 1
                queue.append((nx, ny))
    return distance


def max_moves(kx, ky, positions):
    n = len(positions)
    points = [(p[0], p[1]) for p in positions] + [(kx, ky)]
    gap = []
    for x, y in points:
        distance = knight_distances(x, y)
        gap.append([distance[px * 50 + py] for px, py in points])
    memo = [[-1] * (n + 1) for _ in range(1 << n)]
    full = (1 << n) - 1

    def play(mask, at):
        if mask == full:
            return 0
        if memo[mask][at] >= 0:
            return memo[mask][at]
        alice = bin(mask).count("1") % 2 == 0
        best = 0 if alice else 1 << 62
        for nxt in range(n):
            if mask >> nxt & 1 == 0:
                total = gap[at][nxt] + play(mask | 1 << nxt, nxt)
                best = max(best, total) if alice else min(best, total)
        memo[mask][at] = best
        return best

    return play(0, n)


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def pawns_of(count, kx, ky):
    taken = [False] * 2500
    taken[kx * 50 + ky] = True
    pawns = []
    while len(pawns) < count:
        cell = next_random() % 2500
        if not taken[cell]:
            taken[cell] = True
            pawns.append([cell // 50, cell % 50])
    return pawns


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    global seed
    examples = [(1, 1, [[0, 0]]), (0, 2, [[1, 1], [2, 2], [3, 3]]), (0, 0, [[1, 2], [2, 4]]), (0, 0, [[49, 49]])]
    print(show([max_moves(kx, ky, p) for kx, ky, p in examples]))
    seed = 3283
    big = []
    for count in [15, 10, 10]:
        kx = next_random() % 50
        ky = next_random() % 50
        big.append(max_moves(kx, ky, pawns_of(count, kx, ky)))
    print(show(big))
    total = 0
    check = 0
    for _ in range(300):
        kx = next_random() % 50
        ky = next_random() % 50
        count = 1 + next_random() % 6
        moves = max_moves(kx, ky, pawns_of(count, kx, ky))
        total += moves
        check = (check * 31 + moves) % 1000000007
    print(f"300 random boards: move sum {total}, checksum {check}")


main()
