# LeetCode #2683: Neighboring Bitwise XOR -- the mirror of xor.kara. Every
# original value appears in exactly two of the derived values, so their
# XOR is 0 whenever an original exists, and an original can be built
# whenever it is.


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


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [[1, 1, 0], [1, 1], [1, 0], [0], [1], [1, 0, 1, 0, 0]]
    for d in fixed:
        print(f"{show(d)} -> {str(does_valid_array_exist(d)).lower()}")
    for count, most in [(2000, 12), (3, 16)]:
        valid = check = 0
        for _ in range(count):
            n = most if count == 3 else next_random() % most + 1
            d = [next_random() % 2 for _ in range(n)]
            a = does_valid_array_exist(d)
            valid += 1 if a else 0
            check = (check * 1009 + (2 if a else 1) + n) % 1000000007
        print(f"{count} arrays of up to {most} values: {valid} valid, checksum {check}")


main()
