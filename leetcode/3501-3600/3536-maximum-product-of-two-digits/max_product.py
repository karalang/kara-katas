#!/usr/bin/env python3
# LeetCode #3536: Maximum Product of Two
# Digits -- Python mirror of the star arm:
# one pass over the digits keeping the two
# largest, peeling digits off the right with
# % 10 and // 10. A digit value fills both
# slots only when it occurs at least twice,
# because each occurrence is seen
# separately. Output is byte-identical to
# the Kara arms.


def max_product(n):
    top = 0
    second = 0
    x = n
    while x > 0:
        d = x % 10
        if d > top:
            second = top
            top = d
        elif d > second:
            second = d
        x //= 10
    return top * second


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_n(seed):
    seed, hi = next_random(seed)
    seed, lo = next_random(seed)
    return seed, 10 + (hi * 32768 + lo) % 999999991


def main():
    cases = [31, 22, 124, 10, 19, 99, 100, 101,
             1000000000, 999999999, 987654321,
             123456789, 90, 11, 20, 808, 77]
    print(" ".join(str(max_product(n))
                   for n in cases))
    big = 0
    for n in range(10, 100001):
        big = (big * 131 + max_product(n)) % 1000000007
    print(f"big case: checksum {big}")
    seed = 3536
    check = 0
    for _case in range(1000):
        seed, n = random_n(seed)
        check = (check * 131 + max_product(n)) % 1000000007
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
