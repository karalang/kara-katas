#!/usr/bin/env python3
# Bench for LeetCode #3687: the star arm on
# 20000 cases generated in the loop. The LCG
# seeded 3687 -- state = (state * 1103515245 +
# 12345) % 2147483648 -- continues across
# cases, and each case is 100 elements, each
# element state % 30 + 1 after one LCG step, so
# values span 1..30 and every fee tier is hit
# often. Each case's total late fee -- 1 for a
# 1-day book, 2 per day for 2..5 days, 3 per
# day above 5 -- folds into the sink as check =
# (check * 131 + total) % 1000000007.
# Generation is inside the timed region for
# every implementation. Prints "20000 cases:
# checksum N".
#


def main():
    state = 3687
    check = 0
    for _case in range(20000):
        days = []
        for _i in range(100):
            state = (state * 1103515245
                     + 12345) % 2147483648
            days.append(state % 30 + 1)
        total = sum(
            1 if d == 1
            else 2 * d if 2 <= d <= 5
            else 3 * d if d > 5
            else 0
            for d in days)
        check = (check * 131 + total) \
            % 1000000007
    print(f"20000 cases: checksum {check}")


if __name__ == "__main__":
    main()
