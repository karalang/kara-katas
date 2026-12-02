# LeetCode #2931: Maximum Spending After Buying Items -- the bench's
# Python mirror (spending.kara here): the ★ arm, every value sorted
# rising and the dth paid d times, over the same 40 grids.

seed = 2931


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def max_spending(values):
    all_values = sorted(v for row in values for v in row)
    total = 0
    for d, v in enumerate(all_values):
        total += v * (d + 1)
    return total


def main():
    count, rounds = 40, 10
    grids = []
    for _ in range(count):
        values = []
        for _ in range(10):
            row = []
            for _ in range(10000):
                hi = next_random()
                row.append(1 + (hi * 32768 + next_random()) % 1000000)
            row.sort(reverse=True)
            values.append(row)
        grids.append(values)
    check = 0
    for rnd in range(rounds):
        for values in grids:
            check = (check * 31 + max_spending(values) % 1000000007 + rnd) % 1000000007
    print(f"{count} grids of 10 x 10000, {rounds} rounds: checksum {check}")


main()
