#!/usr/bin/env python3
# LeetCode #3622: Check Divisibility by
# Digit Sum and Product -- Python mirror
# of the star arm: one pass over the
# digits. Peeling the least significant
# digit with x % 10 and dividing by 10
# visits every digit exactly once, so
# the digit sum and digit product are
# accumulated side by side (sum from 0,
# product from 1). The divisor sum +
# product is at least 1 for positive n,
# so the final modulo never divides by
# zero.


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
    # One draw is below 32768, so two draws
    # are combined to cover 1..=1000000.
    seed, hi = next_random(seed)
    seed, lo = next_random(seed)
    return seed, (hi * 32768 + lo) % 1000000 + 1


def main():
    cases = [
        99, 23, 1, 9, 10, 11, 19, 20, 42,
        100, 101, 102, 120, 999, 999999,
        1000000,
    ]
    shown = [
        "true" if check_divisibility(n) else "false"
        for n in cases
    ]
    print(" ".join(shown))
    # the big case: every n in 1..=20000,
    # folded in order.
    big = 0
    for n in range(1, 20001):
        big = fold_check(big, check_divisibility(n))
    print(f"big case: checksum {big}")
    # 1000 random cases from the LCG (seed
    # 3622), two draws per case, covering
    # the full constraint range 1..=1000000.
    seed = 3622
    check = 0
    for _case in range(1000):
        seed, n = random_n(seed)
        check = fold_check(check, check_divisibility(n))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
