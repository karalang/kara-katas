# LeetCode #1386: Cinema Seat Allocation -- Python mirror of the ★ arm:
# the taken seats of each row that has any kept as a bit mask in a dict;
# such a row holds two groups when seats 2 to 9 are free, else one when
# the left (2 to 5), middle (4 to 7) or right (6 to 9) block is; every
# other row holds two.


def max_number_of_families(n, reserved_seats):
    taken = {}
    for row, seat in reserved_seats:
        taken[row] = taken.get(row, 0) | (1 << seat)
    left = 0b0000111100
    middle = 0b0011110000
    right = 0b1111000000
    groups = 2 * (n - len(taken))
    for mask in taken.values():
        if mask & (left | right) == 0:
            groups += 2
        elif mask & left == 0 or mask & middle == 0 or mask & right == 0:
            groups += 1
    return groups


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def seats(rows, count):
    taken = set()
    out = []
    while len(out) < count:
        at = next_random() % (10 * rows)
        if at not in taken:
            taken.add(at)
            out.append([at // 10 + 1, at % 10 + 1])
    return out


def main():
    global seed
    shown = [
        max_number_of_families(3, [[1, 2], [1, 3], [1, 8], [2, 6], [3, 1], [3, 10]]),
        max_number_of_families(2, [[2, 1], [1, 8], [2, 6]]),
        max_number_of_families(4, [[4, 3], [1, 4], [4, 6], [1, 7]]),
        max_number_of_families(1000000000, [[1, 1]]),
        max_number_of_families(1, [[1, 2], [1, 9]]),
        max_number_of_families(1, [[1, 4], [1, 7]]),
        max_number_of_families(1, [[1, 1], [1, 10]]),
    ]
    print(" ".join(str(x) for x in shown))
    seed = 1386
    taken = seats(2000, 10000)
    few = max_number_of_families(2000, taken)
    many = max_number_of_families(1000000000, taken)
    print(f"10^4 seats in 2000 rows: {few} groups, and {many} among 10^9 rows")
    check = 0
    total = 0
    for _ in range(2000):
        rows = 1 + next_random() % 30
        count = 1 + next_random() % min(10 * rows, 60)
        taken = seats(rows, count)
        got = max_number_of_families(rows, taken)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cinemas: {total} groups in all, checksum {check}")


main()
