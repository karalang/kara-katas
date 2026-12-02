# LeetCode #1886: Determine Whether Matrix Can Be Obtained By Rotation -- the ★ arm in Python


def find_rotation(mat, target):
    n = len(mat)
    turns = [True, True, True, True]
    for i in range(n):
        for j in range(n):
            v = mat[i][j]
            if target[i][j] != v:
                turns[0] = False
            if target[j][n - 1 - i] != v:
                turns[1] = False
            if target[n - 1 - i][n - 1 - j] != v:
                turns[2] = False
            if target[n - 1 - j][i] != v:
                turns[3] = False
    return any(turns)


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def turned(m, k):
    n = len(m)
    out = [row[:] for row in m]
    for _ in range(k):
        r = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                r[j][n - 1 - i] = out[i][j]
        out = r
    return out


def mirrored(m):
    return [row[::-1] for row in m]


def random_grid(n):
    return [[next_random() % 2 for _ in range(n)] for _ in range(n)]


def b(x):
    return "true" if x else "false"


def main():
    global seed
    e1 = find_rotation([[0, 1], [1, 0]], [[1, 0], [0, 1]])
    e2 = find_rotation([[0, 1], [1, 1]], [[1, 0], [0, 1]])
    e3 = find_rotation([[0, 0, 0], [0, 1, 0], [1, 1, 1]], [[1, 1, 1], [0, 1, 0], [0, 0, 0]])
    print(f"{b(e1)} {b(e2)} {b(e3)}")
    one = [[1]]
    zero = [[0]]
    corner = [[0, 1, 0], [0, 0, 0], [0, 0, 0]]
    bent = [[1, 1, 0], [0, 0, 0], [0, 1, 0]]
    parts = [
        find_rotation(one, one),
        find_rotation(one, zero),
        find_rotation(corner, corner),
        find_rotation(corner, turned(corner, 1)),
        find_rotation(corner, turned(corner, 2)),
        find_rotation(corner, turned(corner, 3)),
        find_rotation(bent, mirrored(bent)),
    ]
    print(" ".join(b(x) for x in parts))
    seed = 1886
    big = random_grid(10)
    print(f"the most: {b(find_rotation(big, turned(big, 1)))} {b(find_rotation(big, turned(big, 2)))} {b(find_rotation(big, turned(big, 3)))} {b(find_rotation(big, mirrored(big)))}")
    yes = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 4
        mat = random_grid(n)
        if next_random() % 2 == 0:
            target = turned(mat, next_random() % 4)
        else:
            target = random_grid(n)
        r = find_rotation(mat, target)
        if r:
            yes += 1
        check = (check * 31 + (2 if r else 1)) % 1000000007
    print(f"3000 random cases: {yes} true, checksum {check}")


main()
