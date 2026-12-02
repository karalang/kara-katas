# LeetCode #1970: Last Day Where You Can Still Cross -- the ★ arm in Python


def find(parent, x):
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


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_cells(row, col):
    cells = [[r, c] for r in range(1, row + 1) for c in range(1, col + 1)]
    for i in range(len(cells) - 1, 0, -1):
        j = next_random() % (i + 1)
        cells[i], cells[j] = cells[j], cells[i]
    return cells


def main():
    global seed
    one = latest_day_to_cross(2, 2, [[1, 1], [2, 1], [1, 2], [2, 2]])
    two = latest_day_to_cross(2, 2, [[1, 1], [1, 2], [2, 1], [2, 2]])
    three = latest_day_to_cross(3, 3, [[1, 2], [2, 1], [3, 3], [2, 2], [1, 1], [1, 3], [2, 3], [3, 2], [3, 1]])
    print(f"{one} {two} {three}")
    edges = [
        latest_day_to_cross(2, 2, [[2, 1], [2, 2], [1, 1], [1, 2]]),
        latest_day_to_cross(3, 2, [[1, 1], [2, 1], [3, 1], [1, 2], [2, 2], [3, 2]]),
        latest_day_to_cross(2, 2, [[1, 1], [2, 2], [1, 2], [2, 1]]),
        latest_day_to_cross(2, 3, [[1, 1], [1, 2], [1, 3], [2, 1], [2, 2], [2, 3]]),
    ]
    print(" ".join(str(e) for e in edges))
    seed = 1970
    wide = latest_day_to_cross(100, 200, random_cells(100, 200))
    flat = latest_day_to_cross(2, 10000, random_cells(2, 10000))
    tall = latest_day_to_cross(10000, 2, random_cells(10000, 2))
    print(f"the most: {wide} {flat} {tall}")
    check = 0
    total = 0
    for _ in range(3000):
        row = 2 + next_random() % 4
        col = 2 + next_random() % 4
        day = latest_day_to_cross(row, col, random_cells(row, col))
        total += day
        check = (check * 31 + day) % 1000000007
    print(f"3000 random cases: {total} days in all, checksum {check}")


main()
