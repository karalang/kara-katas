# LeetCode #1386 bench -- Python: the ★ arm: the taken seats of each row
# that has any kept as a bit mask in a dict; such a row holds two groups
# when seats 2 to 9 are free, else one when the left, middle or right
# block is; every other row holds two.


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


seed = 1386


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    rows = 4000
    taken = [False] * (10 * rows)
    reserved = []
    while len(reserved) < 10000:
        at = next_random() % (10 * rows)
        if not taken[at]:
            taken[at] = True
            reserved.append([at // 10 + 1, at % 10 + 1])
    check = 0
    for _ in range(1000):
        seed = (seed + check) % 2147483648
        i = next_random() % 10000
        at = next_random() % (10 * rows)
        if not taken[at]:
            taken[(reserved[i][0] - 1) * 10 + reserved[i][1] - 1] = False
            taken[at] = True
            reserved[i] = [at // 10 + 1, at % 10 + 1]
        check = (check * 131 + max_number_of_families(1000000000, reserved)) % 1000000007
    print(f"1000 rounds over 10^4 seats in 10^9 rows: checksum {check}")


main()
