# LeetCode #2959: Number of Possible Sets of Closing Branches -- Python
# mirror of branches.kara (★): every set of branches kept, as a bitmask,
# and Floyd-Warshall over the roads between kept branches.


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


def main():
    count, rounds = 100, 2
    cases = []
    for _ in range(count):
        roads = []
        for _ in range(30):
            u = next_random() % 10
            v = (u + 1 + next_random() % 9) % 10
            roads.append([u, v, 1 + next_random() % 1000])
        limit = next_random() % 3001
        cases.append((limit, roads))
    check = 0
    for rnd in range(rounds):
        for limit, roads in cases:
            check = (check * 31 + number_of_sets(10, limit, roads) + rnd) % 1000000007
    print(f"{count} networks of 10 branches, {rounds} rounds: checksum {check}")


main()
