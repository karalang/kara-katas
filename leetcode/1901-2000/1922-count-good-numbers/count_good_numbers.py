# LeetCode #1922: Count Good Numbers --
# the ★ arm in Python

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


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    print(f"{count_good_numbers(1)} {count_good_numbers(4)} {count_good_numbers(50)}")
    print(f"{count_good_numbers(2)} {count_good_numbers(3)} {count_good_numbers(10)} {count_good_numbers(14)}")
    print(f"the most: {count_good_numbers(1000000000000000)} {count_good_numbers(999999999999999)} {count_good_numbers(562949953421312)}")
    seed = [1922]
    odd = 0
    check = 0
    for _ in range(3000):
        wide = 0
        for _ in range(4):
            wide = wide * 32768 + next_random(seed)
        n = 1 + wide % 1000000000000000
        if n % 2 == 1:
            odd += 1
        check = (check * 31 + count_good_numbers(n)) % MOD
    print(f"3000 random cases: {odd} of an odd length, checksum {check}")


main()
