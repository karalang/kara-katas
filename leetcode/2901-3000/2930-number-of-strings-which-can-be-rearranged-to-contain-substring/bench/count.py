# LeetCode #2930: Number of Strings Which Can Be Rearranged to Contain
# Substring -- the bench's Python mirror (count.kara here): the ★ arm,
# inclusion and exclusion with a square-and-multiply power, for every
# length from 1 to 10^5.
MOD = 1000000007


def power(base, exp):
    result = 1
    b = base % MOD
    e = exp
    while e > 0:
        if e & 1:
            result = result * b % MOD
        b = b * b % MOD
        e >>= 1
    return result


def few_e(others, n):
    # strings of `e` and `others` other letters with at most one `e`
    return (power(others, n) + n % MOD * power(others, n - 1)) % MOD


def string_count(n):
    short = 2 * power(25, n) + few_e(25, n) - power(24, n) - 2 * few_e(24, n) + few_e(23, n)
    return ((power(26, n) - short) % MOD + 2 * MOD) % MOD


def main():
    rounds = 6
    check = 0
    for rnd in range(rounds):
        for n in range(1, 100001):
            check = (check * 31 + string_count(n) + rnd) % 1000000007
    print(f"100000 lengths, {rounds} rounds: checksum {check}")


main()
