# LeetCode #1931: Painting a Grid With Three Different Colors --
# the ★ arm in Python

MOD = 1000000007


def columns(m):
    out = []
    for code in range(3 ** m):
        cells = []
        rest = code
        for _ in range(m):
            cells.append(rest % 3)
            rest //= 3
        if all(cells[r] != cells[r - 1] for r in range(1, m)):
            out.append(cells)
    return out


def color_the_grid(m, n):
    cols = columns(m)
    k = len(cols)
    fits = [[all(cols[a][r] != cols[b][r] for r in range(m)) for b in range(k)] for a in range(k)]
    ways = [1] * k
    for _ in range(1, n):
        nxt = [0] * k
        for a in range(k):
            for b in range(k):
                if fits[a][b]:
                    nxt[b] = (nxt[b] + ways[a]) % MOD
        ways = nxt
    total = 0
    for w in ways:
        total = (total + w) % MOD
    return total


seed = [1931]


def next_random():
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    f = color_the_grid
    print(f"{f(1, 1)} {f(1, 2)} {f(5, 5)}")
    print(f"{f(1, 3)} {f(2, 2)} {f(3, 1)} {f(5, 1)} {f(5, 2)}")
    print(f"the most: {f(1, 1000)} {f(3, 1000)} {f(5, 1000)}")
    check = 0
    for _ in range(100):
        m = 1 + next_random() % 5
        n = 1 + next_random() % 1000
        check = (check * 31 + f(m, n)) % MOD
    print(f"100 random cases: checksum {check}")


main()
