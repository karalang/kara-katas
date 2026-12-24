#!/usr/bin/env python3
# LeetCode #3536 bench -- Python: the star
# arm (one pass keeping the two largest
# digits) on 8000000 values generated in the
# loop from the LCG (seed 3536): each step
# advances seed = (seed * 1103515245 +
# 12345) % 2147483648 and takes n = 10 +
# seed % 999999991, covering the full
# constraint range 10..=10^9. Generation is
# inside the timed region. The checksum
# folds in every answer as check = (check *
# 131 + got) % 1000000007.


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


def main():
    seed = 3536
    check = 0
    for _i in range(8000000):
        seed = (seed * 1103515245 + 12345) % 2147483648
        n = 10 + seed % 999999991
        check = (check * 131 + max_product(n)) % 1000000007
    print(f"8000000 values: checksum {check}")


if __name__ == "__main__":
    main()
