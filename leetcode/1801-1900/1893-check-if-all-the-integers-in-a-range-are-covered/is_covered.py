# LeetCode #1893: Check if All the Integers in a Range Are Covered --
# the ★ arm in Python


def is_covered(ranges, left, right):
    diff = [0] * 52
    for a, b in ranges:
        diff[a] += 1
        diff[b + 1] -= 1
    held = 0
    for x in range(1, 51):
        held += diff[x]
        if left <= x <= right and held == 0:
            return False
    return True


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def b(x):
    return "true" if x else "false"


def main():
    global seed
    print(f"{b(is_covered([[1, 2], [3, 4], [5, 6]], 2, 5))} {b(is_covered([[1, 10], [10, 20]], 21, 21))}")
    parts = [
        is_covered([[4, 4]], 4, 4),
        is_covered([[4, 4]], 5, 5),
        is_covered([[1, 3], [4, 6]], 1, 6),
        is_covered([[1, 3], [5, 6]], 1, 6),
        is_covered([[1, 5], [2, 8], [7, 9]], 1, 9),
        is_covered([[2, 8]], 1, 8),
        is_covered([[6, 9], [1, 2], [3, 5]], 1, 9),
    ]
    print(" ".join(b(x) for x in parts))
    ones = [[x, x] for x in range(1, 51)]
    holed = [[x, x] for x in range(1, 51) if x != 37]
    print(f"the most: {b(is_covered(ones, 1, 50))} {b(is_covered(holed, 1, 50))} {b(is_covered(holed, 38, 50))} {b(is_covered([[1, 50]], 1, 50))}")
    seed = 1893
    yes = 0
    check = 0
    for _ in range(3000):
        m = 1 + next_random() % 6
        ranges = []
        for _ in range(m):
            x = 1 + next_random() % 20
            y = 1 + next_random() % 20
            ranges.append([min(x, y), max(x, y)])
        x = 1 + next_random() % 20
        y = 1 + next_random() % 20
        r = is_covered(ranges, min(x, y), max(x, y))
        if r:
            yes += 1
        check = (check * 31 + (2 if r else 1)) % 1000000007
    print(f"3000 random cases: {yes} covered, checksum {check}")


if __name__ == "__main__":
    main()
