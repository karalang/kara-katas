# LeetCode #1861: Rotating the Box -- the ★ arm in Python


def rotate_the_box(grid):
    m = len(grid)
    n = len(grid[0])
    out = [["."] * m for _ in range(n)]
    for i in range(m):
        land = n - 1
        for j in range(n - 1, -1, -1):
            c = grid[i][j]
            if c == "*":
                out[j][m - 1 - i] = "*"
                land = j - 1
            elif c == "#":
                out[land][m - 1 - i] = "#"
                land -= 1
    return out


# ---- test harness ---------------------------------------------------------

seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def grid(rows):
    return [list(r) for r in rows]


def show(g):
    return "/".join("".join(r) for r in g)


def cell():
    r = next_random() % 3
    return "#" if r == 0 else "*" if r == 1 else "."


def main():
    global seed
    print(show(rotate_the_box(grid(["#.#"]))))
    print(show(rotate_the_box(grid(["#.*.", "##*."]))))
    print(show(rotate_the_box(grid(["##*.*.", "###*..", "###.#."]))))
    print(" ".join(show(rotate_the_box(grid(g))) for g in [["#"], ["*"], ["."], ["..##"], ["#.#*"], ["#", ".", "*"]]))
    seed = 1861
    big = [[cell() for _ in range(500)] for _ in range(500)]
    full = [["#"] * 500 for _ in range(500)]
    for i in range(500):
        full[i][0] = "."
    most = 0
    for g in [rotate_the_box(big), rotate_the_box(full)]:
        for row in g:
            for c in row:
                most = (most * 31 + ord(c)) % 1000000007
    print(f"the most: checksum {most}")
    check = 0
    for _ in range(3000):
        m = 1 + next_random() % 6
        n = 1 + next_random() % 6
        g = [[cell() for _ in range(n)] for _ in range(m)]
        for c in show(rotate_the_box(g)):
            check = (check * 31 + ord(c)) % 1000000007
        check = (check * 31 + 1) % 1000000007
    print(f"3000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
