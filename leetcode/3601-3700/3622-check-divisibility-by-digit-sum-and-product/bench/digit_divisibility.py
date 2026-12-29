#!/usr/bin/env python3
# LeetCode #3622 bench -- Python: the star
# arm (one pass over the digits,
# accumulating digit sum and product
# side by side, then n % (sum + product)
# == 0) on 5000000 random n in
# 1..=1000000 from the LCG (seed 3622,
# two draws per case combined as
# (hi * 32768 + lo) % 1000000 + 1, since
# one draw is below 32768). Each case
# draws n, checks it, and folds the
# answer (1 for true, 0 for false) into
# the checksum. Generation is inside the
# timed region.

def check_divisibility(n):
    if n <= 0:
        return False
    total = 0
    product = 1
    x = n
    while x > 0:
        d = x % 10
        total += d
        product *= d
        x = x // 10
    return n % (total + product) == 0


def fold_check(check, got):
    return (check * 131 + (1 if got else 0)) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_n(seed):
    seed, hi = next_random(seed)
    seed, lo = next_random(seed)
    return seed, (hi * 32768 + lo) % 1000000 + 1


def main():
    seed = 3622
    check = 0
    for _case in range(5000000):
        seed, n = random_n(seed)
        check = fold_check(check, check_divisibility(n))
    print(f"5000000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
