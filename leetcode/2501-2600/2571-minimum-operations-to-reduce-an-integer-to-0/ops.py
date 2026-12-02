# LeetCode #2571: Minimum Operations to Reduce an Integer to 0 -- mirrors
# the ★ arm, ops.kara: greedy from the lowest bit.


def min_operations(n):
    ops = 0
    while n > 0:
        if n & 1 == 0:
            n >>= 1
        elif n & 3 == 3:
            n += 1
            ops += 1
        else:
            n -= 1
            ops += 1
    return ops


seed = 2571


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    for n in [39, 54, 1, 2, 3, 7, 0b1011011, 0b110110111, 65535, 100000]:
        print(f"{n} -> {min_operations(n)}")
    total = check = 0
    for n in range(1, 2001):
        a = min_operations(n)
        total += a
        check = (check * 31 + a) % 1000000007
    print(f"n from 1 to 2000: total {total}, checksum {check}")
    total = check = 0
    for _ in range(20):
        hi = next_random()
        n = (hi * 32768 + next_random()) % 100000 + 1
        a = min_operations(n)
        total += a
        check = (check * 31 + a) % 1000000007
    print(f"20 random n to 10^5: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
