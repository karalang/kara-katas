# LeetCode #2931: Maximum Spending After Buying Items -- the Python
# mirror of the ★ arm (spending.kara): every value sorted rising, the
# dth paid d times.


def max_spending(values):
    all_values = sorted(v for row in values for v in row)
    return sum(v * (d + 1) for d, v in enumerate(all_values))


def main():
    seed = 2931

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    print(f"{max_spending([[8, 5, 2], [6, 4, 1], [9, 7, 3]])} {max_spending([[10, 8, 6, 4, 2], [9, 7, 5, 3, 2]])}")
    print(f"{max_spending([[1000000] * 10000 for _ in range(10)])}")
    check = 0
    for c in range(2003):
        m = 1 + next_random() % 10 if c < 2000 else 10
        n = 1 + next_random() % 30 if c < 2000 else 10000
        top = [10, 1000, 1000000][next_random() % 3]
        values = []
        for _ in range(m):
            row = []
            for _ in range(n):
                hi = next_random()
                row.append(1 + (hi * 32768 + next_random()) % top)
            row.sort(reverse=True)
            values.append(row)
        check = (check * 31 + max_spending(values) % 1000000007) % 1000000007
    print(f"2003 random grids: checksum {check}")


main()
