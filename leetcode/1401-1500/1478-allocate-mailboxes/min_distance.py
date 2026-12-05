# LeetCode #1478: Allocate Mailboxes -- Python mirror of min_distance.kara:
# the houses sorted, one mailbox's cost for each run of houses built from
# the run inside it, and a table over the first j houses rolled forward
# one mailbox at a time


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


# ---- test harness ---------------------------------------------------------

seed = 1478


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw(n, top):
    taken = [False] * (top + 1)
    out = []
    while len(out) < n:
        p = 1 + next_random() % top
        if not taken[p]:
            taken[p] = True
            out.append(p)
    return out


def main():
    print(f"{min_distance([1, 4, 8, 10, 20], 3)} {min_distance([2, 3, 5, 12, 18], 2)}")
    e = [
        min_distance([7], 1),
        min_distance([5, 1, 9, 3], 4),
        min_distance([1, 10000], 1),
        min_distance([1, 5, 10000], 1),
        min_distance([20, 1, 8, 10, 4], 3),
        min_distance([1, 2, 3, 9001, 9002, 9003], 2),
    ]
    print(" ".join(map(str, e)))
    houses = draw(100, 10000)
    most = [str(min_distance(houses, k)) for k in [1, 10, 50, 100]]
    print(f"100 houses: {' '.join(most)}")
    check = 0
    for _ in range(2000):
        n = 1 + next_random() % 30
        top = n + next_random() % (1001 - n)
        houses = draw(n, top)
        k = 1 + next_random() % n
        check = (check * 31 + min_distance(houses, k)) % 1000000007
    print(f"2000 random streets: checksum {check}")


main()
