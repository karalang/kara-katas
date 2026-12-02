# LeetCode #2930: Number of Strings Which Can Be Rearranged to Contain
# Substring -- the Python mirror of the ★ arm (count.kara): inclusion and
# exclusion over the three ways to fall short of "leet".
MOD = 1000000007


def few_e(others, n):
    # strings of `e` and `others` other letters with at most one `e`
    return (pow(others, n, MOD) + n % MOD * pow(others, n - 1, MOD)) % MOD


def string_count(n):
    short = 2 * pow(25, n, MOD) + few_e(25, n) - pow(24, n, MOD) - 2 * few_e(24, n) + few_e(23, n)
    return (pow(26, n, MOD) - short) % MOD


def main():
    print(f"{string_count(4)} {string_count(10)}")
    print(f"{string_count(100000)}")
    check = 0
    for n in range(1, 301):
        check = (check * 31 + string_count(n)) % 1000000007
    print(f"300 lengths: checksum {check}")


main()
