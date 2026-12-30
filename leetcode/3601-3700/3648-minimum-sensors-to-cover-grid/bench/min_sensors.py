#!/usr/bin/env python3
# Bench for LeetCode #3648: the star arm's
# closed form -- ceil(n / (2k + 1)) *
# ceil(m / (2k + 1)) by ceiling division --
# answering 4000000 queries. Queries come
# from the LCG seeded 3648 (state = (state *
# 1103515245 + 12345) % 2147483648, draw =
# state / 65536): three draws a query give
# n and m in 1..1000 and k in 0..1000, the
# full constraint box, so both ceiling
# divisions do real work on every query and
# the serial LCG dependency keeps the loop
# from vectorizing away. The sink folds
# every answer as check = (check * 131 +
# ans) % 1000000007 and prints "4000000
# cases: checksum N".
#


def min_sensors(n, m, k):
    width = 2 * k + 1
    return (-(-n // width)
            * -(-m // width))


def main():
    seed = 3648
    check = 0
    for _case in range(4000000):
        seed = (seed * 1103515245
                + 12345) % 2147483648
        n = 1 + (seed // 65536) % 1000
        seed = (seed * 1103515245
                + 12345) % 2147483648
        m = 1 + (seed // 65536) % 1000
        seed = (seed * 1103515245
                + 12345) % 2147483648
        k = (seed // 65536) % 1001
        check = (check * 131
                 + min_sensors(n, m, k)) \
            % 1000000007
    print(f"4000000 cases: checksum {check}")


if __name__ == "__main__":
    main()
