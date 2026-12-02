# LeetCode #2959: Number of Possible Sets of Closing Branches -- mirror
# of branches.kara (★): every set of branches kept, as a bitmask, and
# Floyd-Warshall over the roads between kept branches.


def number_of_sets(n, max_distance, roads):
    far = (2**63 - 1) // 4
    count = 0
    for mask in range(1 << n):
        dist = [[far] * n for _ in range(n)]
        for b in range(n):
            dist[b][b] = 0
        for u, v, w in roads:
            if mask >> u & 1 and mask >> v & 1 and w < dist[u][v]:
                dist[u][v] = w
                dist[v][u] = w
        for via in range(n):
            if not mask >> via & 1:
                continue
            for i in range(n):
                for j in range(n):
                    if dist[i][via] + dist[via][j] < dist[i][j]:
                        dist[i][j] = dist[i][via] + dist[via][j]
        if all(not (mask >> i & 1 and mask >> j & 1) or dist[i][j] <= max_distance for i in range(n) for j in range(n)):
            count += 1
    return count


seed = 2959


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_roads(n, count, top):
    roads = []
    for _ in range(count):
        u = next_random() % n
        v = (u + 1 + next_random() % (n - 1)) % n
        roads.append([u, v, 1 + next_random() % top])
    return roads


def main():
    a = number_of_sets(3, 5, [[0, 1, 2], [1, 2, 10], [0, 2, 10]])
    b = number_of_sets(3, 5, [[0, 1, 20], [0, 1, 10], [1, 2, 2], [0, 2, 2]])
    print(f"{a} {b} {number_of_sets(1, 10, [])}")
    full = random_roads(10, 20, 1000)
    sets = [number_of_sets(10, t * 500, full) for t in range(9)]
    print("[" + ", ".join(str(x) for x in sets) + "]")
    total = 0
    check = 0
    for _ in range(1000):
        n = 2 + next_random() % 7
        count = next_random() % 17
        top = [10, 1000][next_random() % 2]
        roads = random_roads(n, count, top)
        limit = next_random() % (3 * top + 1)
        found = number_of_sets(n, limit, roads)
        total += found
        check = (check * 31 + found) % 1000000007
    print(f"1000 random cases: {total} sets, checksum {check}")


main()
