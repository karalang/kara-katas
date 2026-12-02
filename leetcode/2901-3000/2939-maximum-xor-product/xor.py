# LeetCode #2939: Maximum Xor Product -- mirror of xor.kara (★): shared
# low bits set in both factors, each differing bit, highest first, given
# to the factor smaller on the bits above.
MOD = 1000000007


def maximum_xor_product(a, b, n):
    x = 0
    for i in range(n - 1, -1, -1):
        bit = 1 << i
        above_a = (a ^ x) >> (i + 1)
        above_b = (b ^ x) >> (i + 1)
        if a & bit == b & bit:
            if a & bit == 0:
                x |= bit
        elif above_a <= above_b:
            if a & bit == 0:
                x |= bit
        elif b & bit == 0:
            x |= bit
    return ((a ^ x) % MOD) * ((b ^ x) % MOD) % MOD


seed = 2939


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_below(bits):
    x = 0
    for _ in range(4):
        x = x * 32768 + next_random()
    return x % (1 << bits)


def main():
    print(f"{maximum_xor_product(12, 5, 4)} {maximum_xor_product(6, 7, 5)} {maximum_xor_product(1, 6, 3)}")
    ones = (1 << 50) - 1
    print(f"{maximum_xor_product(0, 0, 50)} {maximum_xor_product(ones, 0, 50)} {maximum_xor_product(ones, ones, 0)}")
    check = 0
    for _ in range(30000):
        bits = [3, 20, 50][next_random() % 3]
        a = random_below(bits)
        b = random_below(bits)
        n = next_random() % 51
        check = (check * 31 + maximum_xor_product(a, b, n)) % 1000000007
    print(f"30000 random triples: checksum {check}")


if __name__ == "__main__":
    main()
