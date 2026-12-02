# LeetCode #1883: Minimum Skips to Arrive at Meeting On Time -- the bench in
# Python: the same ★ algorithm and workload as min_skips.kara.


def min_skips(dist, speed, hours_before):
    n = len(dist)
    INF = 2**63 - 1
    best = [[INF] * (n + 1) for _ in range(n + 1)]
    best[0][0] = 0
    for i in range(n):
        row = best[i]
        nxt = best[i + 1]
        d = dist[i]
        last = i + 1 == n
        for j in range(i + 1):
            if row[j] == INF:
                continue
            arrive = row[j] + d
            rested = arrive if last else (arrive + speed - 1) // speed * speed
            if rested < nxt[j]:
                nxt[j] = rested
            if arrive < nxt[j + 1]:
                nxt[j + 1] = arrive
    for j in range(n + 1):
        if best[n][j] <= hours_before * speed:
            return j
    return -1


seed = 1883


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    cases = []
    for _ in range(20):
        dist = [1 + next_random() % 100000 for _ in range(1000)]
        speed = 1 + next_random() % 1000
        total = sum(dist)
        hours = total // speed + 1 + next_random() % 1000
        cases.append((dist, speed, hours))
    check = 0
    for call in range(100):
        dist, speed, hours = cases[(check * 7 + call) % 20]
        r = min_skips(dist, speed, hours)
        check = (check * 31 + r + 2) % 1000000007
    print(f"100 calls: checksum {check}")


main()
