# LeetCode #1931: Painting a Grid With Three Different Colors -- bench: the
# ★ arm, 480 calls of 4 or 5 rows and 500 to 1000 columns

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


def main():
    check = 0
    for i in range(480):
        m = 4 + (check + i) % 2
        n = 500 + (check + 7 * i) % 501
        check = (check * 31 + color_the_grid(m, n)) % 1000000007
    print(f"480 calls: checksum {check}")


main()
