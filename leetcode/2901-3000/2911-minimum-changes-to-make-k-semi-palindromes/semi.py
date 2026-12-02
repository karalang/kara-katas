# LeetCode #2911: Minimum Changes to Make K Semi-palindromes -- the
# Python mirror of the ★ arm (semi.kara): the cost of every substring
# over its proper divisors, then a partition table.

INF = 10**9


def minimum_changes(s, k):
    n = len(s)
    cost = [[INF] * (n + 1) for _ in range(n + 1)]
    for i in range(n):
        for j in range(i + 2, n + 1):
            length = j - i
            for d in range(1, length):
                if length % d:
                    continue
                changes = 0
                for r in range(d):
                    lo, hi = i + r, j - d + r
                    while lo < hi:
                        if s[lo] != s[hi]:
                            changes += 1
                        lo += d
                        hi -= d
                cost[i][j] = min(cost[i][j], changes)
    best = [[INF] * (k + 1) for _ in range(n + 1)]
    best[0][0] = 0
    for j in range(2, n + 1):
        for p in range(1, k + 1):
            for i in range(2 * (p - 1), j - 1):
                if best[i][p - 1] < INF:
                    best[j][p] = min(best[j][p], best[i][p - 1] + cost[i][j])
    return best[n][k]


seed = 2911


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(minimum_changes("abcac", 2), minimum_changes("abcdef", 2), minimum_changes("aabbaa", 3))
    total = check = 0
    for c in range(303):
        n = 2 + next_random() % 59 if c < 300 else 200
        letters = 1 + next_random() % 26
        s = "".join(chr(97 + next_random() % letters) for _ in range(n))
        k = 1 + next_random() % (n // 2)
        changes = minimum_changes(s, k)
        total += changes
        check = (check * 31 + changes) % 1000000007
    print(f"303 random cases: changes total {total}, checksum {check}")


main()
