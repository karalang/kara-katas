# LeetCode #2939 bench -- mirror of xor.kara: shared low bits set in both
# factors, each differing bit, highest first, given to the factor
# smaller on the bits above.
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
    count, rounds = 100000, 5
    cases = []
    for _ in range(count):
        a = random_below(50)
        b = random_below(50)
        n = 40 + next_random() % 11
        cases.append((a, b, n))
    check = 0
    for rnd in range(rounds):
        for a, b, n in cases:
            check = (check * 31 + maximum_xor_product(a, b, n) + rnd) % 1000000007
    print(f"{count} triples, {rounds} rounds: checksum {check}")


main()
