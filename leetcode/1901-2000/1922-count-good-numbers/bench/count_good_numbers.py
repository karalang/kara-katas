# LeetCode #1922: Count Good Numbers -- bench: the ★ arm, 1000000 calls,
# each number of places up to 10^15 drawn from the checksum so far

MOD = 1000000007


def power(base, exp):
    result = 1
    b = base % MOD
    e = exp
    while e > 0:
        if e % 2 == 1:
            result = result * b % MOD
        b = b * b % MOD
        e //= 2
    return result


def count_good_numbers(n):
    return power(5, (n + 1) // 2) * power(4, n // 2) % MOD


def main():
    check = 0
    for i in range(1000000):
        n = 1 + (check * 1000003 + i * 7919) % 1000000000000000
        check = (check * 31 + count_good_numbers(n)) % MOD
    print(f"1000000 calls: checksum {check}")


main()
