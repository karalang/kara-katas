# LeetCode #1969: Minimum Non-Zero Product of the Array Elements -- the ★ arm in Python

MOD = 1000000007


def power(base, e):
    result = 1
    b = base % MOD
    while e > 0:
        if e % 2 == 1:
            result = result * b % MOD
        b = b * b % MOD
        e //= 2
    return result


def min_non_zero_product(p):
    top = (1 << p) - 1
    return top % MOD * power(top - 1, (1 << (p - 1)) - 1) % MOD


def main():
    print(f"{min_non_zero_product(1)} {min_non_zero_product(2)} {min_non_zero_product(3)}")
    print(f"{min_non_zero_product(4)} {min_non_zero_product(5)} {min_non_zero_product(30)} {min_non_zero_product(31)}")
    print(f"the most: {min_non_zero_product(60)}")
    check = 0
    for p in range(1, 61):
        check = (check * 31 + min_non_zero_product(p)) % 1000000007
    print(f"every p: checksum {check}")


main()
