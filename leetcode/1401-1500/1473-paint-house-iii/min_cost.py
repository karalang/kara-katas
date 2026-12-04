# LeetCode #1473: Paint House III -- Python mirror of min_cost.kara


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


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw(m, n, painted, top):
    houses, cost = [], []
    for _ in range(m):
        color = 1 + next_random() % n if next_random() % painted == 0 else 0
        houses.append(color)
        cost.append([1 + next_random() % top for _ in range(n)])
    return houses, cost


def main():
    global seed
    leet = [[1, 10], [10, 1], [10, 1], [1, 10], [5, 1]]
    ones = [[1] * 3 for _ in range(4)]
    print(min_cost([0, 0, 0, 0, 0], leet, 5, 2, 3))
    print(min_cost([0, 2, 1, 2, 0], leet, 5, 2, 3))
    print(min_cost([3, 1, 2, 3], ones, 4, 3, 3))
    print(min_cost([0], [[7]], 1, 1, 1))
    print(min_cost([1, 1, 2, 2, 1], [[9] * 2 for _ in range(5)], 5, 2, 3))
    print(min_cost([0, 0, 0], [[4] for _ in range(3)], 3, 1, 2))
    print(min_cost([1, 2, 1, 2], [[9] * 2 for _ in range(4)], 4, 2, 3))
    seed = 1473
    houses, cost = draw(100, 20, 4, 10000)
    opn, open_cost = draw(100, 20, 1000000, 10000)
    print(f"100 houses: {min_cost(houses, cost, 100, 20, 30)} {min_cost(houses, cost, 100, 20, 50)} "
          f"{min_cost(opn, open_cost, 100, 20, 1)} {min_cost(opn, open_cost, 100, 20, 100)}")
    check = 0
    none = 0
    for _ in range(2000):
        m = 1 + next_random() % 12
        n = 1 + next_random() % 5
        painted = 2 + next_random() % 4
        top = 1 + next_random() % 10000
        target = 1 + next_random() % m
        houses, cost = draw(m, n, painted, top)
        got = min_cost(houses, cost, m, n, target)
        if got == -1:
            none += 1
        check = (check * 31 + got + 1) % 1000000007
    print(f"2000 random streets: {none} with no way, checksum {check}")


main()
