#!/usr/bin/env python3
# LeetCode #3663: Find The Least
# Frequent Digit -- Python mirror of the
# star arm. One pass peeling digits with
# % 10 and // 10 fills a fixed ten-slot
# frequency table; scanning the slots in
# increasing digit order and replacing
# the answer only on a strictly smaller
# positive count makes the smallest
# digit win every tie, and absent
# digits, count 0, are ignored. Zero
# answers 0 and a negative n answers for
# its absolute value. The output is
# byte-identical to the Kara arms.


def least_frequent_digit(n):
    if n == 0:
        return 0
    counts = [0] * 10
    x = -n if n < 0 else n
    while x > 0:
        counts[x % 10] += 1
        x //= 10
    best = 0
    best_count = 11
    for d in range(10):
        if 0 < counts[d] < best_count:
            best = d
            best_count = counts[d]
    return best


def fold(check, ans):
    return (check * 131 + ans) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    return 100000000 + (1234567 * t) % 900000000


def random_case(rng):
    length = 1 + rng.next() % 7
    n = 1 + rng.next() % 9
    for _ in range(1, length):
        n = n * 10 + rng.next() % 10
    return n


def main():
    cases = [
        1553322,
        723344511,
        1,
        8,
        10,
        1000,
        1002,
        11111,
        112233,
        1122334,
        4444,
        1023456789,
        2147483647,
        1000000000,
        999999999,
        123456789,
        987654321,
        1122,
        2211,
        555444333,
        77778888,
        101010,
        2024,
        9009,
        123321,
        1223334444,
        50005,
    ]
    print(" ".join(str(least_frequent_digit(n))
                   for n in cases))
    big = 0
    for t in range(200):
        big = fold(big,
                   least_frequent_digit(big_case(t)))
    print(f"big case: checksum {big}")
    rng = Lcg(3663)
    check = 0
    for _ in range(1000):
        check = fold(check,
                     least_frequent_digit(
                         random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
