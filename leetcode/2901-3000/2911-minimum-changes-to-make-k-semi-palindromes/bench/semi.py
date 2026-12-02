# LeetCode #2911: Minimum Changes to Make K Semi-palindromes -- the
# bench's Python mirror (see semi.kara).

NONE = 1000000000


def minimum_changes(s, k):
    b = s.encode()
    n = len(b)
    cost = [[NONE] * (n + 1) for _ in range(n + 1)]
    for i in range(n):
        for j in range(i + 2, n + 1):
            length = j - i
            for d in range(1, length):
                if length % d != 0:
                    continue
                changes = 0
                for r in range(d):
                    lo, hi = i + r, j - d + r
                    while lo < hi:
                        if b[lo] != b[hi]:
                            changes += 1
                        lo += d
                        hi -= d
                cost[i][j] = min(cost[i][j], changes)
    best = [[NONE] * (k + 1) for _ in range(n + 1)]
    best[0][0] = 0
    for j in range(2, n + 1):
        for p in range(1, k + 1):
            for i in range(2 * (p - 1), j - 1):
                if best[i][p - 1] < NONE:
                    best[j][p] = min(best[j][p], best[i][p - 1] + cost[i][j])
    return best[n][k]


def main():
    seed = 2911

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    count, rounds, n = 30, 2, 200
    cases = []
    for _ in range(count):
        letters = 1 + next_random() % 26
        s = "".join(chr(97 + next_random() % letters) for _ in range(n))
        k = 1 + next_random() % (n // 2)
        cases.append((s, k))
    total = 0
    check = 0
    for rnd in range(rounds):
        for s, k in cases:
            changes = minimum_changes(s, k)
            total += changes
            check = (check * 31 + changes + rnd) % 1000000007
    print(f"{count} strings of {n}, {rounds} rounds: changes total {total}, checksum {check}")


main()
