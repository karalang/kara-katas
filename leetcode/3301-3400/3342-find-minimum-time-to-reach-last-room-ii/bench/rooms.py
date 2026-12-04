# LeetCode #3342 -- the bench, in Python, the same as rooms.kara: Dijkstra
# over the rooms with a heap of (time, row, column); stepping into a
# neighbour waits for it to open, then takes 1 second out of a room whose
# row and column add up to an even number and 2 out of an odd one.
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


def main():
    # 20 grids of 300 by 300 rooms, all drawn before
    # any is answered, with times from 0 to a top of 0 to 9999
    seed = [3342]
    grids = []
    for _ in range(20):
        top = next_random(seed) % 10000
        grids.append(random_grid(seed, 300, 300, top))
    total = 0
    check = 0
    for grid in grids:
        time = min_time_to_reach(grid)
        total += time
        check = (check * 31 + time) % 1000000007
    print(f"{len(grids)} grids of 300 by 300: sum {total}, checksum {check}")


main()
