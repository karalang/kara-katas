# LeetCode #3122 -- the ★ arm's mirror: best[v] is the cheapest for the
# columns so far with the last one made all v, and the next column's
# best[v] adds its cells that are not v to the cheapest best[u], u != v.


def minimum_operations(grid):
    rows = len(grid)
    cols = len(grid[0])
    best = [0] * 10
    for j in range(cols):
        have = [0] * 10
        for i in range(rows):
            have[grid[i][j]] += 1
        nxt = [0] * 10
        for v in range(10):
            cheapest = min(best[u] for u in range(10) if u != v)
            nxt[v] = cheapest + rows - have[v]
        best = nxt
    return min(best)


seed = 3122


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def grid(rows, cols, lean):
    favourite = [next_random() % 10 for _ in range(cols)]
    out = []
    for _ in range(rows):
        row = []
        for j in range(cols):
            row.append(favourite[j] if next_random() % 10 < lean else next_random() % 10)
        out.append(row)
    return out


def main():
    print(f"{minimum_operations([[1, 0, 2], [1, 0, 2]])} {minimum_operations([[1, 1, 1], [0, 0, 0]])} {minimum_operations([[1], [2], [3]])}")
    wide = grid(1000, 1000, 5)
    print(f"{minimum_operations(wide)}")
    total = 0
    check = 0
    for _ in range(5000):
        rows = 1 + next_random() % 6
        cols = 1 + next_random() % 6
        lean = next_random() % 11
        g = grid(rows, cols, lean)
        operations = minimum_operations(g)
        total += operations
        check = (check * 31 + operations) % 1000000007
    print(f"5000 random grids: operation sum {total}, checksum {check}")


main()
