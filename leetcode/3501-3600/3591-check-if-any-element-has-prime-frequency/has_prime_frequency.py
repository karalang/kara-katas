#!/usr/bin/env python3
# LeetCode #3591: Check if Any Element Has
# Prime Frequency -- Python mirror of the
# star arm: a 101-slot frequency array
# indexed by the value itself (the value
# bound is 0..100), a sieve up to n for the
# primality of the counts, then a scan of
# the finished table for a prime count. The
# counting pass finishes before any count is
# judged, since a frequency that is prime
# midway can still grow into a composite.
# The output is byte-identical to the Kara
# arms.


def has_prime_frequency(nums):
    n = len(nums)
    is_prime = [True] * (n + 1)
    is_prime[0] = False
    if n >= 1:
        is_prime[1] = False
    p = 2
    while p * p <= n:
        if is_prime[p]:
            m = p * p
            while m <= n:
                is_prime[m] = False
                m += p
        p += 1
    counts = [0] * 101
    for x in nums:
        counts[x] += 1
    for c in counts:
        if c >= 2 and is_prime[c]:
            return True
    return False


def fold_check(check, got):
    return (check * 131
            + (1 if got else 0)) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    n = 1 + rng.next() % 20
    return [rng.next() % 10 for _ in range(n)]


def main():
    cases = [
        [1, 2, 3, 4, 5, 4],
        [1, 2, 3, 4, 5],
        [2, 2, 2, 4, 4],
        [7],
        [7, 7],
        [0, 0, 0, 0],
        [100, 100, 100, 100, 100],
        [0, 0, 0, 0, 0, 0],
        [1, 1, 1, 1, 2, 2, 2, 2],
        [1, 1, 1, 1, 2, 2, 2],
        [3, 3, 3, 3, 3, 3, 3],
        [3, 3, 3, 3, 3, 3, 3, 3, 3],
        [1, 1, 2, 2, 3, 3, 4, 4],
        [1, 1, 1, 1, 2, 2, 2, 2,
         3, 3, 3, 3],
        [0, 100],
        [0, 0, 100, 100, 100, 100],
        [5, 5, 5, 5, 5, 5, 5, 5, 5, 5],
        [5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5],
        [9, 9, 8, 8, 8, 8, 7, 7, 7, 7, 7, 7],
        [],
    ]
    shown = [has_prime_frequency(c)
             for c in cases]
    print(" ".join("true" if x else "false"
                   for x in shown))
    big = 0
    for f in range(101):
        big = fold_check(
            big, has_prime_frequency([42] * f))
    for f in range(21):
        for g in range(21):
            big = fold_check(
                big, has_prime_frequency(
                    [1] * f + [2] * g))
    print(f"big case: checksum {big}")
    rng = Lcg(3591)
    check = 0
    for _ in range(1000):
        check = fold_check(
            check,
            has_prime_frequency(random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
