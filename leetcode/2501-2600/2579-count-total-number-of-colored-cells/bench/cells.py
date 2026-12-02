# LeetCode #2579: Count Total Number of Colored Cells -- the ★ arm's
# closed form, benched; mirrors cells.kara.


def colored_cells(n):
    return 2 * n * (n - 1) + 1


seed = 2579


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    check = 0
    for _ in range(20000000):
        hi = next_random()
        n = hi * 32768 % 100000 + next_random() % 2 + 1
        check = (check * 31 + colored_cells(n)) % 1000000007
    print(f"20000000 values of n to 10^5: checksum {check}")


main()
