#!/usr/bin/env python3
# LeetCode #3556 bench -- Python: the
# star arm (enumerate substrings by
# growing the value, odd trial
# division, a set of distinct primes,
# sum the three largest) on 10000
# digit strings of length 10 generated
# in the loop from the LCG (seed
# 3556), each digit uniform in 0..9.
# Generation is inside the timed
# region. The checksum folds in every
# answer as check = (check * 131 + got
# % 1000000007 + 1) % 1000000007.


def is_prime_trial(x):
    if x < 2:
        return False
    if x % 2 == 0:
        return x == 2
    d = 3
    while d * d <= x:
        if x % d == 0:
            return False
        d += 2
    return True


def sum_of_largest_primes(s):
    digits = [int(ch) for ch in s]
    primes = set()
    for i in range(len(digits)):
        value = 0
        for j in range(i, len(digits)):
            value = value * 10 + digits[j]
            if is_prime_trial(value):
                primes.add(value)
    return sum(sorted(primes, reverse=True)[:3])


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3556
    check = 0
    for _case in range(10000):
        chars = []
        for _i in range(10):
            seed, draw = next_random(seed)
            chars.append(str(draw % 10))
        got = sum_of_largest_primes("".join(chars))
        check = (check * 131 + got % 1000000007 + 1) % 1000000007
    print(f"10000 cases: checksum {check}")


if __name__ == "__main__":
    main()
