#!/usr/bin/env python3
# LeetCode #3577: Count the Number of
# Computer Unlocking Permutations --
# Python mirror of the star arm: if any
# later complexity is at most
# complexity[0], that computer can never
# be unlocked and the answer is 0;
# otherwise computer 0 unlocks every
# other computer directly, so the tail
# may be ordered arbitrarily and the
# answer is (n - 1)! modulo 1000000007,
# accumulated by hand as in the Kara arm.
# The output is byte-identical to the
# Kara arms.


def count_permutations(complexity):
    n = len(complexity)
    for i in range(1, n):
        if complexity[i] <= complexity[0]:
            return 0
    ans = 1
    for i in range(2, n):
        ans = ans * i % 1000000007
    return ans


def fold_check(check, got):
    return (check * 131 + got % 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    n = 2 + rng.next() % 7
    return [1 + rng.next() % 4 for _ in range(n)]


def main():
    cases = [
        [1, 2, 3],
        [3, 3, 3, 4, 4, 4],
        [1, 2],
        [2, 1],
        [1, 1],
        [2, 3, 4, 5],
        [1, 3, 2],
        [5, 6, 7, 8, 9, 10],
        [1, 1000000000, 999999999],
        [999999999, 1000000000, 1000000000],
        [4, 5, 6, 4],
        [4, 5, 3, 6],
        [1, 2, 3, 4, 5, 6, 7, 8],
        [2, 3, 3, 3],
    ]
    shown = [count_permutations(c) for c in cases]
    print(" ".join(str(x) for x in shown))
    vals = [1, 2, 3, 4]
    big = 0
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    for e in range(4):
                        complexity = [vals[a], vals[b],
                                      vals[c], vals[d],
                                      vals[e]]
                        big = fold_check(
                            big,
                            count_permutations(complexity))
    print(f"big case: checksum {big}")
    rng = Lcg(3577)
    check = 0
    for _ in range(1000):
        complexity = random_case(rng)
        check = fold_check(check,
                           count_permutations(complexity))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
