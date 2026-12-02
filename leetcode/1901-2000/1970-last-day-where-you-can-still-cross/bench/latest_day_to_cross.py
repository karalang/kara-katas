# LeetCode #1970 bench: ten orders of the 2 * 10^4 cells of a grid of 100
# rows by 200 columns drawn once; then 500 calls of the ★ arm, each on the
# order the checksum so far picks.


def find(parent, x):
    # the root of `x`'s set, every node on the way pointed at it
    root = x
    while parent[root] != root:
        root = parent[root]
    y = x
    while parent[y] != root:
        nxt = parent[y]
        parent[y] = root
        y = nxt
    return root


def latest_day_to_cross(row, col, cells):
    # the days run backwards, each cell turned back to land and joined to
    # its land neighbours in a union-find, with two more nodes for the top
    # and the bottom row; the first day, counted back, on which they meet
    # is the last one a walk can cross
    n = row * col
    top = n
    bottom = n + 1
    parent = list(range(n + 2))
    land = [False] * n
    steps = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    for day in range(n - 1, -1, -1):
        r = cells[day][0] - 1
        c = cells[day][1] - 1
        at = r * col + c
        land[at] = True
        if r == 0:
            a = find(parent, at)
            parent[a] = find(parent, top)
        if r == row - 1:
            a = find(parent, at)
            parent[a] = find(parent, bottom)
        for dr, dc in steps:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < row and 0 <= nc < col and land[nr * col + nc]:
                a = find(parent, at)
                parent[a] = find(parent, nr * col + nc)
        if find(parent, top) == find(parent, bottom):
            return day
    return 0


seed = 1970


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


orders = []
for _ in range(10):
    cells = [[r, c] for r in range(1, 101) for c in range(1, 201)]
    for i in range(len(cells) - 1, 0, -1):
        j = next_random() % (i + 1)
        cells[i], cells[j] = cells[j], cells[i]
    orders.append(cells)
check = 0
for _ in range(500):
    day = latest_day_to_cross(100, 200, orders[check % 10])
    check = (check * 31 + day) % 1000000007
print(f"500 calls: checksum {check}")
