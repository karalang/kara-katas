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


def main():
    count, rows, cols = 8, 600, 600
    grids = []
    for g in range(count):
        lean = g % 8
        favourite = [next_random() % 10 for _ in range(cols)]
        grid = []
        for _ in range(rows):
            row = []
            for j in range(cols):
                row.append(favourite[j] if next_random() % 10 < lean else next_random() % 10)
            grid.append(row)
        grids.append(grid)
    check = 0
    for _ in range(15):
        for grid in grids:
            check = (check * 31 + minimum_operations(grid)) % 1000000007
    print(f"{count} grids of {rows} x {cols}, 15 rounds: checksum {check}")


main()
