# LeetCode #1883: Minimum Skips to Arrive at Meeting On Time -- the ★ arm in Python


def min_skips(dist, speed, hours_before):
    n = len(dist)
    INF = 2**63 - 1
    best = [[INF] * (n + 1) for _ in range(n + 1)]
    best[0][0] = 0
    for i in range(n):
        for j in range(i + 1):
            if best[i][j] == INF:
                continue
            arrive = best[i][j] + dist[i]
            rested = arrive if i + 1 == n else (arrive + speed - 1) // speed * speed
            best[i + 1][j] = min(best[i + 1][j], rested)
            best[i + 1][j + 1] = min(best[i + 1][j + 1], arrive)
    for j in range(n + 1):
        if best[n][j] <= hours_before * speed:
            return j
    return -1


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    print(f"{min_skips([1, 3, 2], 4, 2)} {min_skips([7, 3, 5, 5], 2, 10)} {min_skips([7, 3, 5, 5], 1, 10)}")
    edges = [
        min_skips([5], 5, 1),
        min_skips([6], 5, 1),
        min_skips([1, 1], 2, 1),
        min_skips([1, 1, 1], 3, 1),
        min_skips([3, 3, 3], 2, 5),
        min_skips([100000] * 3, 1000000, 1),
    ]
    print(" ".join(str(x) for x in edges))
    seed = 1883
    dist = [1 + next_random() % 100000 for _ in range(1000)]
    total = sum(dist)
    a = min_skips(dist, 1000000, 10000000)
    b = min_skips(dist, 7, total // 7 + 1)
    c = min_skips(dist, 1000, total // 1000 + 500)
    d = min_skips([100000] * 1000, 1000000, 100)
    print(f"the most: {a} {b} {c} {d}")
    check = 0
    never = 0
    for _ in range(3000):
        n = 1 + next_random() % 8
        dist = [1 + next_random() % 9 for _ in range(n)]
        speed = 1 + next_random() % 6
        hours = 1 + next_random() % 15
        r = min_skips(dist, speed, hours)
        if r < 0:
            never += 1
        check = (check * 31 + r + 2) % 1000000007
    print(f"3000 random cases: {never} never on time, checksum {check}")


main()
