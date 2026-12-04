# LeetCode #1473: Paint House III -- bench, Python mirror of
# min_cost.kara


def min_cost(houses, cost, m, n, target):
    never = 1000000000
    best = [[never] * (n + 1) for _ in range(target + 1)]
    for c in range(1, n + 1):
        if houses[0] == 0:
            best[1][c] = cost[0][c - 1]
        elif houses[0] == c:
            best[1][c] = 0
    for i in range(1, m):
        nxt = [[never] * (n + 1) for _ in range(target + 1)]
        for k in range(1, target + 1):
            for c in range(1, n + 1):
                if houses[i] != 0 and houses[i] != c:
                    continue
                least = best[k][c]
                for p in range(1, n + 1):
                    if p != c:
                        least = min(least, best[k - 1][p])
                if least < never:
                    nxt[k][c] = least + (cost[i][c - 1] if houses[i] == 0 else 0)
        best = nxt
    answer = min(best[target][1:])
    return -1 if answer == never else answer


seed = 1473


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    houses, cost = [], []
    for _ in range(100):
        color = 1 + next_random() % 20 if next_random() % 10 == 0 else 0
        houses.append(color)
        cost.append([1 + next_random() % 10000 for _ in range(20)])
    check = 0
    for pass_ in range(400):
        cost[check % 100][(check // 100) % 20] = 1 + (check // 7) % 10000
        target = 10 + (check + pass_) % 30
        got = min_cost(houses, cost, 100, 20, target)
        check = (check * 31 + got + 2) % 1000000007
    print(f"400 passes over 100 houses and 20 colors: checksum {check}")


main()
