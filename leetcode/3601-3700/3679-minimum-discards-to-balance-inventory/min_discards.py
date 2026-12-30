# LeetCode #3679: Minimum Discards to Balance
# Inventory -- the star arm mirrored in
# Python. A sliding window keeps per-type kept
# counts in a dict: the item kept w days ago
# leaves before today's decision, and today is
# kept exactly when fewer than m of its type
# were kept in the previous w - 1 days. The
# output is byte-identical to the Kara arms.


MOD = 1000000007


def min_arrivals_to_discard(arrivals, w, m):
    counts = {}
    kept = [False] * len(arrivals)
    discards = 0
    for i, x in enumerate(arrivals):
        if i >= w and kept[i - w]:
            old = arrivals[i - w]
            counts[old] = counts.get(old, 0) - 1
        c = counts.get(x, 0)
        if c < m:
            kept[i] = True
            counts[x] = c + 1
        else:
            discards += 1
    return discards


def fold(check, ans):
    return (check * 131 + ans) % MOD


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    n = 6 + t % 7
    w = 2 + (7 * t) % (n - 1)
    m = 1 + t % 2
    arrivals = [1 + (37 * i + 11 * t) % 3
                for i in range(n)]
    return arrivals, w, m


def random_case(rng):
    n = 1 + rng.next() % 12
    types = 1 + rng.next() % 4
    w = 1 + rng.next() % n
    m = 1 + rng.next() % w
    arrivals = [1 + rng.next() % types
                for _ in range(n)]
    return arrivals, w, m


def main():
    cases = [
        [1, 2, 1, 3, 1],
        [1, 2, 3, 3, 3, 4],
        [],
        [7],
        [5, 5],
        [5, 5],
        [5, 5, 5],
        [5, 5, 5],
        [1, 1, 1, 1],
        [1, 2, 1, 2, 1, 2],
        [1, 2, 3, 1, 2, 3],
        [100000, 100000, 100000],
        [1, 1, 2, 1, 1],
        [3, 3, 3, 3, 3],
        [1, 2, 3, 4, 5],
        [2, 2, 1, 2, 2],
        [1, 3, 1, 3, 1, 3, 1],
        [9, 9, 9, 9],
    ]
    ws = [4, 3, 1, 1, 2, 2, 2, 3, 3,
          3, 3, 3, 2, 4, 5, 4, 4, 1]
    ms = [2, 2, 1, 1, 1, 2, 1, 2, 1,
          1, 1, 2, 1, 3, 1, 2, 2, 1]
    print(" ".join(
        str(min_arrivals_to_discard(a, w, m))
        for a, w, m in zip(cases, ws, ms)))
    big = 0
    for t in range(200):
        arrivals, w, m = big_case(t)
        big = fold(big, min_arrivals_to_discard(
            arrivals, w, m))
    print(f"big case: checksum {big}")
    rng = Lcg(3679)
    check = 0
    for _ in range(1000):
        arrivals, w, m = random_case(rng)
        check = fold(check,
                     min_arrivals_to_discard(
                         arrivals, w, m))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
