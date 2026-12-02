# LeetCode #2683: Neighboring Bitwise XOR -- benchmark. The ★ arm's test:
# the derived values XORed together, an original existing when that is
# 0. The same workload as xor.kara.


def does_valid_array_exist(derived):
    x = 0
    for d in derived:
        x ^= d
    return x == 0


seed = 2683


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def place(n):
    a = next_random()
    b = next_random()
    return (a * 32768 + b) % n


def main():
    n = 1000000
    derived = [next_random() % 2 for _ in range(n)]
    check = 0
    for p in range(500):
        flips = next_random() % 1000 + 1
        for _ in range(flips):
            i = place(n)
            derived[i] = 1 - derived[i]
        a = does_valid_array_exist(derived)
        check = (check * 1009 + (2 if a else 1) + p) % 1000000007
    print(f"500 passes over 1000000 values: checksum {check}")


main()
