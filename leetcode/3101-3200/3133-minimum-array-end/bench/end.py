# LeetCode #3133 -- the ★ arm's mirror: the last element is x with n - 1
# written into its zero bits, lowest first.


def min_end(n, x):
    result = x
    rest = n - 1
    bit = 0
    while rest > 0:
        if (x >> bit) & 1 == 0:
            result |= (rest & 1) << bit
            rest >>= 1
        bit += 1
    return result


def main():
    count = 1200000
    check = 0
    for i in range(count):
        n = 1 + i * 2654435761 % 100000000
        x = 1 + (i * 40503 + 12345) % 100000000
        check = (check * 31 + min_end(n, x) % 1000000007) % 1000000007
    print(f"{count} pairs up to 10^8: checksum {check}")


main()
