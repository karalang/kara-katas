# LeetCode #3125 -- the ★ arm's mirror: the largest x is the highest power
# of two in n, less one.


def max_number(n):
    top = 1 << (n.bit_length() - 1)
    return top - 1


seed = 3125


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(f"{max_number(7)} {max_number(9)} {max_number(17)}")
    check = 0
    for n in range(1, 100001):
        check = (check * 31 + max_number(n)) % 1000000007
    print(f"n from 1 to 100000: checksum {check}")
    check = 0
    for _ in range(200000):
        wide = (next_random() << 45) + (next_random() << 30) + (next_random() << 15) + next_random()
        n = 1 + wide % (1000000000000000 >> (next_random() % 50))
        check = (check * 31 + max_number(n) % 1000000007) % 1000000007
    print(f"200000 random n: checksum {check}")


main()
