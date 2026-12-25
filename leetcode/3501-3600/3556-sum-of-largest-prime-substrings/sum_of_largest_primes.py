#!/usr/bin/env python3
# LeetCode #3556: Sum of Largest Prime
# Substrings -- Python mirror of the
# star arm: enumerate every substring
# by growing its value digit by digit
# from each start (leading zeros
# contribute nothing), test each value
# by trial division over odd divisors
# up to its square root, collect the
# primes in a set, and sum the three
# largest. Output is byte-identical to
# the Kara arms.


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


def random_case(seed):
    seed, draw = next_random(seed)
    kind = draw % 10
    chars = []
    if kind < 8:
        for _ in range(10):
            seed, draw = next_random(seed)
            chars.append(str((draw % 5) * 2))
    else:
        seed, draw = next_random(seed)
        n = 1 + draw % 6
        for _ in range(n):
            seed, draw = next_random(seed)
            chars.append(str(draw % 10))
    return seed, "".join(chars)


def fold_check(check, got):
    return (check * 131 + got % 1000000007 + 1) % 1000000007


def main():
    cases = [
        "12234", "111", "0", "1", "2",
        "02", "20", "101", "222", "2357",
        "0002", "100", "9999999999",
        "1111111111", "1010101010",
        "9876543210",
    ]
    shown = [sum_of_largest_primes(c) for c in cases]
    print(" ".join(str(x) for x in shown))
    big = 0
    for d in range(10):
        big = fold_check(
            big, sum_of_largest_primes(str(d) * 10))
        for phase in range(2):
            alternating = "".join(
                str(d) if (i + phase) % 2 == 0 else "0"
                for i in range(10))
            big = fold_check(
                big, sum_of_largest_primes(alternating))
    for source in ["3141592653", "9876543210"]:
        for length in range(1, 11):
            big = fold_check(
                big,
                sum_of_largest_primes(source[:length]))
    for zeros in range(7):
        big = fold_check(
            big,
            sum_of_largest_primes("0" * zeros + "2357"))
        big = fold_check(
            big,
            sum_of_largest_primes("2357" + "0" * zeros))
    print(f"big case: checksum {big}")
    seed = 3556
    check = 0
    for _case in range(1000):
        seed, s = random_case(seed)
        check = fold_check(check, sum_of_largest_primes(s))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
