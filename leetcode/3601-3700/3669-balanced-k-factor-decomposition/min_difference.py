# LeetCode #3669: Balanced K-Factor
# Decomposition -- the star arm mirrored
# in Python. Split n into exactly k
# positive integers with product n,
# minimizing max - min; the answer is
# canonicalized to the sorted tuple,
# lexicographically smallest among the
# optima, which the statement accepts
# (any optimal decomposition, any order)
# and which makes every arm agree element
# for element. The output is byte-
# identical to the Kara arms.
#


def min_difference(n, k):
    if n <= 0 or k <= 0:
        return []
    if k == 1:
        return [n]
    best = [None, n]

    def search(rem, slots, start, cur):
        if slots == 1:
            if rem >= start:
                cand = cur + [rem]
                r = cand[-1] - cand[0]
                if r < best[1]:
                    best[0] = cand
                    best[1] = r
            return
        d = start
        while d ** slots <= rem:
            if rem % d == 0:
                search(rem // d, slots - 1, d,
                       cur + [d])
            d += 1

    search(n, k, 1, [])
    return best[0]


def fold(check, x):
    return (check * 131 + x) % 1000000007


def fold_all(check, out):
    for x in out:
        check = fold(check, x)
    return check


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def divisor_count(n):
    return sum(1 for d in range(1, n + 1)
               if n % d == 0)


def big_case(t):
    k = 2 + t % 4
    lo, span = {2: (25, 15), 3: (7, 5),
                 4: (5, 3), 5: (4, 2)}[k]
    n = 1
    for i in range(k):
        n *= lo + (37 * t + 53 * i) % span
    return [n, k]


def random_case(rng):
    while True:
        n = 4 + rng.next() % 197
        k = 2 + rng.next() % 4
        if k < divisor_count(n):
            return [n, k]


def format_case(out):
    return " ".join(str(x) for x in out)


def main():
    cases = [
        [100, 2],
        [44, 3],
        [12, 3],
        [4, 2],
        [13, 2],
        [64, 3],
        [36, 2],
        [81, 4],
        [20, 4],
        [42, 4],
        [72, 5],
        [100, 3],
        [16, 4],
        [625, 4],
        [59049, 5],
        [32768, 5],
        [100000, 5],
        [99991, 2],
    ]
    print(" | ".join(
        format_case(min_difference(n, k))
        for n, k in cases))
    big = 0
    for t in range(200):
        n, k = big_case(t)
        big = fold_all(
            big, min_difference(n, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3669)
    check = 0
    for _ in range(1000):
        n, k = random_case(rng)
        check = fold_all(
            check, min_difference(n, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
