# LeetCode #1992: Find All Groups of Farmland -- the ★ arm in Python


def find_farmland(land):
    # the grid scanned row by row; the first cell of a group met is its
    # top left corner, and the group runs down and right from it while
    # the land does; its cells are marked seen
    m, n = len(land), len(land[0])
    seen = [[False] * n for _ in range(m)]
    groups = []
    for r in range(m):
        for c in range(n):
            if land[r][c] == 0 or seen[r][c]:
                continue
            bottom = r
            while bottom + 1 < m and land[bottom + 1][c] == 1:
                bottom += 1
            right = c
            while right + 1 < n and land[r][right + 1] == 1:
                right += 1
            for i in range(r, bottom + 1):
                for j in range(c, right + 1):
                    seen[i][j] = True
            groups.append([r, c, bottom, right])
    return groups


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_land(m, n, tries, most):
    land = [[0] * n for _ in range(m)]
    for _ in range(tries):
        r = next_random() % m
        c = next_random() % n
        h = 1 + next_random() % most
        w = 1 + next_random() % most
        r2, c2 = min(r + h - 1, m - 1), min(c + w - 1, n - 1)
        clear = all(land[i][j] == 0 for i in range(max(r - 1, 0), min(r2 + 2, m)) for j in range(max(c - 1, 0), min(c2 + 2, n)))
        if clear:
            for i in range(r, r2 + 1):
                for j in range(c, c2 + 1):
                    land[i][j] = 1
    return land


def shown(groups):
    return "[" + ",".join(f"[{g[0]},{g[1]},{g[2]},{g[3]}]" for g in sorted(groups)) + "]"


def fold(groups):
    check = len(groups)
    for g in sorted(groups):
        for v in g:
            check = (check * 31 + v + 1) % 1000000007
    return check


def main():
    global seed
    f = find_farmland
    print(f"{shown(f([[1, 0, 0], [0, 1, 1], [0, 1, 1]]))} {shown(f([[1, 1], [1, 1]]))} {shown(f([[0]]))}")
    edges = [
        shown(f([[1]])),
        shown(f([[1, 1, 1, 1, 1]])),
        shown(f([[1], [1], [1]])),
        shown(f([[1, 0, 0], [0, 1, 0], [0, 0, 1]])),
        shown(f([[1, 0, 1], [0, 0, 0], [1, 0, 1]])),
    ]
    print(" ".join(edges))
    seed = 1992
    full = [[1] * 300 for _ in range(300)]
    dots = [[1 if r % 2 == 0 and c % 2 == 0 else 0 for c in range(300)] for r in range(300)]
    random = random_land(300, 300, 3000, 20)
    a, b, c = f(full), f(dots), f(random)
    print(f"the most: {shown(a)} {len(b)} groups to {fold(b)}, {len(c)} groups to {fold(c)}")
    total = 0
    check = 0
    for _ in range(3000):
        m = 1 + next_random() % 8
        n = 1 + next_random() % 8
        tries = 1 + next_random() % 6
        groups = f(random_land(m, n, tries, 4))
        total += len(groups)
        check = (check * 31 + fold(groups)) % 1000000007
    print(f"3000 random cases: {total} groups, checksum {check}")


main()
