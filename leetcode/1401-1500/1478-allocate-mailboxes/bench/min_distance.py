# LeetCode #1478: Allocate Mailboxes -- bench, Python mirror of
# min_distance.kara


def min_distance(houses, k):
    h = sorted(houses)
    n = len(h)
    cost = [[0] * n for _ in range(n)]
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            inner = cost[i + 1][j - 1] if length > 2 else 0
            cost[i][j] = inner + h[j] - h[i]
    far = 2147483647
    best = [far] * (n + 1)
    best[0] = 0
    for _ in range(k):
        nxt = [far] * (n + 1)
        nxt[0] = 0
        for j in range(1, n + 1):
            for i in range(j):
                if best[i] < far:
                    nxt[j] = min(nxt[j], best[i] + cost[i][j - 1])
        best = nxt
    return best[n]


seed = 1478


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    taken = [False] * 10001
    houses = []
    while len(houses) < 100:
        p = 1 + next_random() % 10000
        if not taken[p]:
            taken[p] = True
            houses.append(p)
    check = 0
    for pss in range(500):
        p = 1 + check % 10000
        if not taken[p]:
            i = check % 100
            taken[houses[i]] = False
            taken[p] = True
            houses[i] = p
        k = 1 + (check // 100) % 100
        check = (check * 31 + min_distance(houses, k) + pss) % 1000000007
    print(f"500 passes over 100 houses: checksum {check}")


main()
