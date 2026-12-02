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


seed = 3133


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw(top):
    a = next_random()
    b = next_random()
    return 1 + (a * 32768 + b) % top


def main():
    print(f"{min_end(3, 4)} {min_end(2, 7)}")
    print(f"{min_end(100000000, 100000000)} {min_end(100000000, 1)} {min_end(1, 100000000)} {min_end(1, 1)}")
    check = 0
    for _ in range(3000):
        n = draw(100000000)
        x = draw(100000000)
        check = (check * 31 + min_end(n, x) % 1000000007) % 1000000007
    for _ in range(3000):
        n = draw(64)
        x = draw(64)
        check = (check * 31 + min_end(n, x)) % 1000000007
    print(f"6000 random pairs: checksum {check}")


main()
