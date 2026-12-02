# LeetCode #1992 bench: ten 300 by 300 grids of up to 3000 random
# rectangles of land, sides up to 20, drawn once; then 600 calls of the ★
# arm, each on the grid the checksum so far picks, the groups folded into
# the checksum in the order found.


def find_farmland(land):
    # the grid scanned row by row; the first cell of a group met is its
    # top left corner, as the groups are rectangles, and the group runs
    # down and right from it while the land does. Its cells are marked
    # seen, so no other cell of it starts a group
    m, n = len(land), len(land[0])
    seen = [[False] * n for _ in range(m)]
    groups = []
    for r in range(m):
        row = land[r]
        for c in range(n):
            if row[c] == 0 or seen[r][c]:
                continue
            bottom = r
            while bottom + 1 < m and land[bottom + 1][c] == 1:
                bottom += 1
            right = c
            while right + 1 < n and row[right + 1] == 1:
                right += 1
            for i in range(r, bottom + 1):
                for j in range(c, right + 1):
                    seen[i][j] = True
            groups.append([r, c, bottom, right])
    return groups


seed = 1992


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


# a 300 by 300 grid with up to 3000 random rectangles of land placed where
# each would touch no other, sides up to 20
def random_land():
    m, n = 300, 300
    land = [[0] * n for _ in range(m)]
    for _ in range(3000):
        r = next_random() % m
        c = next_random() % n
        h = 1 + next_random() % 20
        w = 1 + next_random() % 20
        r2, c2 = min(r + h - 1, m - 1), min(c + w - 1, n - 1)
        clear = all(land[i][j] == 0 for i in range(max(r - 1, 0), min(r2 + 2, m)) for j in range(max(c - 1, 0), min(c2 + 2, n)))
        if clear:
            for i in range(r, r2 + 1):
                for j in range(c, c2 + 1):
                    land[i][j] = 1
    return land


grids = [random_land() for _ in range(10)]
check = 0
for _ in range(600):
    for g in find_farmland(grids[check % 10]):
        for v in g:
            check = (check * 31 + v + 1) % 1000000007
print(f"600 calls: checksum {check}")
