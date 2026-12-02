# LeetCode #2579: Count Total Number of Colored Cells -- the ★ arm's
# closed form, mirrored; prints what cells.kara prints.


def colored_cells(n):
    return 2 * n * (n - 1) + 1


seed = 2579


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    for n in [1, 2, 3, 4, 10, 1000]:
        print(f"n = {n} -> {colored_cells(n)}")
    for count, top in [(2000, 100), (20, 1000)]:
        total = check = 0
        for _ in range(count):
            n = next_random() % top + 1
            cells = colored_cells(n)
            total += cells
            check = (check * 31 + cells) % 1000000007
        print(f"{count} values of n to {top}: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
