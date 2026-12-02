# LeetCode #3044 -- the ★ arm's mirror: every number grown from every
# cell in the eight directions, primes over 10 counted in a dict.


def is_prime(x):
    if x < 2:
        return False
    d = 2
    while d * d <= x:
        if x % d == 0:
            return False
        d += 1
    return True


def most_frequent_prime(mat):
    m, n = len(mat), len(mat[0])
    counts = {}
    for i in range(m):
        for j in range(n):
            for di in (-1, 0, 1):
                for dj in (-1, 0, 1):
                    if di == 0 and dj == 0:
                        continue
                    value = mat[i][j]
                    r, c = i + di, j + dj
                    while 0 <= r < m and 0 <= c < n:
                        value = value * 10 + mat[r][c]
                        if value > 10 and is_prime(value):
                            counts[value] = counts.get(value, 0) + 1
                        r += di
                        c += dj
    best, most = -1, 0
    for p, count in counts.items():
        if count > most or (count == most and p > best):
            best, most = p, count
    return best


seed = 3044


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    a = most_frequent_prime([[1, 1], [9, 9], [1, 1]])
    b = most_frequent_prime([[7]])
    c = most_frequent_prime([[9, 7, 8], [4, 6, 5], [2, 8, 6]])
    print(f"{a} {b} {c}")
    ones = [[1] * 6 for _ in range(6)]
    turns = [[1 + (i * 6 + j) % 9 for j in range(6)] for i in range(6)]
    print(f"{most_frequent_prime(ones)} {most_frequent_prime(turns)}")
    total = 0
    check = 0
    for _ in range(2000):
        m = 1 + nr() % 6
        n = 1 + nr() % 6
        odd = nr() % 2 == 0
        mat = []
        for _ in range(m):
            row = []
            for _ in range(n):
                d = nr() % 9
                row.append(d // 2 * 2 + 1 if odd else 1 + d)
            mat.append(row)
        prime = most_frequent_prime(mat)
        total += prime
        check = (check * 31 + prime + 1) % 1000000007
    print(f"2000 random grids: prime sum {total}, checksum {check}")


main()
