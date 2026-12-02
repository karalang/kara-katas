# LeetCode #3044 -- the bench twin of primes.py.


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
    count, size, rounds = 4000, 6, 5
    cases = [[[1 + nr() % 9 for _ in range(size)] for _ in range(size)] for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for mat in cases:
            check = (check * 31 + most_frequent_prime(mat) + 1 + rnd) % 1000000007
    print(f"{count} grids of {size} by {size}, {rounds} rounds: checksum {check}")


main()
