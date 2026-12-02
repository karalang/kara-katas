# LeetCode #2543: Check if Point Is Reachable -- Python mirror of the ★
# arm (reach.kara): the gcd by Euclid, and reachable when it is a power
# of two.


def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def is_reachable(x, y):
    g = gcd(x, y)
    return bin(g).count("1") == 1


seed = 2543


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    x = next_random()
    return x * 32768 + next_random()


fixed = [(6, 9), (4, 7), (1, 1), (2, 2), (3, 3), (1024, 4096), (12, 18), (1000000000, 6), (536870912, 1), (999999999, 3)]
for x, y in fixed:
    print(f"({x}, {y}) -> {'true' if is_reachable(x, y) else 'false'}")
for count, top, factored in [(2000, 40, False), (20, 1000000, False), (20, 1000, True)]:
    yes = 0
    check = 0
    for _ in range(count):
        f = 1
        if factored:
            # a power of two to 2^9, or an odd number to 15
            if next_random() % 2 == 0:
                f = 1 << (next_random() % 10)
            else:
                f = next_random() % 8 * 2 + 1
        x = (wide_random() % top + 1) * f
        y = (wide_random() % top + 1) * f
        r = is_reachable(x, y)
        if r:
            yes += 1
        check = (check * 3 + (1 if r else 0)) % 1000000007
    shown = " times a common factor" if factored else ""
    print(f"{count} points to {top}{shown}: {yes} reachable, checksum {check}")
