# LeetCode #3342 -- the ★ arm in Python: Dijkstra over the rooms with a
# heap of (time, row, column); stepping into a neighbour waits for it to
# open, then takes 1 second out of a room whose row and column add up to
# an even number, 2 out of an odd one.
import heapq


def min_time_to_reach(move_time):
    n = len(move_time)
    m = len(move_time[0])
    best = [[2**63 - 1] * m for _ in range(n)]
    best[0][0] = 0
    queue = [(0, 0, 0)]
    steps = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    while queue:
        time, r, c = heapq.heappop(queue)
        if r == n - 1 and c == m - 1:
            return time
        if time > best[r][c]:
            continue
        cost = 1 if (r + c) % 2 == 0 else 2
        for dr, dc in steps:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < m:
                arrive = max(time, move_time[nr][nc]) + cost
                if arrive < best[nr][nc]:
                    best[nr][nc] = arrive
                    heapq.heappush(queue, (arrive, nr, nc))
    return best[n - 1][m - 1]


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_grid(seed, n, m, top):
    return [[next_random(seed) % (top + 1) for _ in range(m)] for _ in range(n)]


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    examples = [
        [[0, 4], [4, 4]],
        [[0, 0, 0, 0], [0, 0, 0, 0]],
        [[0, 1], [1, 2]],
        [[0, 0], [5, 5], [0, 0]],
        [[0, 100, 0], [0, 0, 0]],
    ]
    print(show([min_time_to_reach(g) for g in examples]))
    seed = [3342]
    late = [[0] * 200 for _ in range(200)]
    late[199][199] = 1000000000
    big = [[[0] * 750 for _ in range(750)], late, random_grid(seed, 200, 200, 10000)]
    print(show([min_time_to_reach(g) for g in big]))
    total = 0
    check = 0
    for _ in range(2000):
        n = 2 + next_random(seed) % 9
        m = 2 + next_random(seed) % 9
        top = next_random(seed) % 100
        grid = random_grid(seed, n, m, top)
        grid[0][0] = 0
        time = min_time_to_reach(grid)
        total += time
        check = (check * 31 + time) % 1000000007
    print(f"2000 random grids: sum {total}, checksum {check}")


main()
