#!/usr/bin/env python3
# LeetCode #3618: Split Array by Prime
# Indices -- the star arm mirrored in
# Python. Split nums into A (elements
# at prime indices) and B (all other
# elements) and return |sum(A) -
# sum(B)|, an empty array summing to
# 0.
#
# One sieve of Eratosthenes over the
# index range 0..n-1 marks every prime
# index (0 and 1 unmarked, multiples
# of each prime p unmarked from p *
# p), then a single signed accumulator
# adds nums[i] at prime indices and
# subtracts it elsewhere, ending at
# sum(A) - sum(B); the absolute value
# is the answer. Output is byte-
# identical to split_array.kara.


def split_array(nums):
    n = len(nums)
    is_prime = [True] * n
    if n > 0:
        is_prime[0] = False
    if n > 1:
        is_prime[1] = False
    p = 2
    while p * p < n:
        if is_prime[p]:
            for j in range(p * p, n, p):
                is_prime[j] = False
        p += 1
    diff = 0
    for i in range(n):
        if is_prime[i]:
            diff += nums[i]
        else:
            diff -= nums[i]
    return abs(diff)


# ---- test harness
# ------------------------ The same
# cases as the Kara harness: the two
# examples, the extras (empty array,
# single elements, the first prime
# index, ones of length 10/11/12,
# +-10^9 values), then the 200
# constructed big cases and the 1000
# random cases from the LCG (seed
# 3618), every checksum folding an
# answer as check = (check * 131 + ans
# % 1000000007) % 1000000007.


def fold(check, ans):
    return (check * 131 + ans % 1000000007) \
        % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(rng):
    n = 150 + rng.next() % 101
    return [((rng.next() * 32768 + rng.next())
             % 2000000001) - 1000000000
            for _ in range(n)]


def random_case(rng):
    n = rng.next() % 31
    return [rng.next() % 41 - 20
            for _ in range(n)]


def main():
    cases = [
        [2, 3, 4],
        [-1, 5, 7, 0],
        [],
        [5],
        [-5],
        [5, 7],
        [5, 7, 11],
        [0, 0, 0, 0],
        [10, 20, 30, 40, 50, 60],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [-10, -20, -30, -40],
        [1000000000, 1000000000, 1000000000],
        [-1000000000, 0, 1000000000, 1000000000],
        [3, 1, 4, 1, 5, 9, 2, 6],
        [0, 0, 100],
        [100, 0, 0],
        [-1, -1, -1, -1, -1, -1],
        [7, -7, 7, -7, 7, -7, 7],
        [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
        [0, 0, -9, 0, 0, -9],
        [1000000000, -1000000000, 1000000000,
            -1000000000, 1000000000],
    ]
    print(" ".join(str(split_array(c))
                   for c in cases))
    rng = Lcg(3618)
    big = 0
    for _ in range(200):
        big = fold(big, split_array(big_case(rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3618)
    check = 0
    for _ in range(1000):
        check = fold(
            check,
            split_array(random_case(rng)))
    print(f"1000 random cases: "
          f"checksum {check}")


if __name__ == "__main__":
    main()
