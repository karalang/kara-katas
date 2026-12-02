# LeetCode #1893: Check if All the Integers in a Range Are Covered -- the bench
# in Python: the same ★ algorithm and workload as is_covered.kara.


def is_covered(ranges, left, right):
    diff = [0] * 52
    for r in ranges:
        diff[r[0]] += 1
        diff[r[1] + 1] -= 1
    held = 0
    for x in range(1, 51):
        held += diff[x]
        if left <= x <= right and held == 0:
            return False
    return True


seed = 1893


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    cases = []
    for _ in range(1000):
        ranges = []
        for _ in range(50):
            a = 1 + next_random() % 50
            b = min(a + next_random() % 4, 50)
            ranges.append([a, b])
        a = 1 + next_random() % 50
        b = min(a + next_random() % 8, 50)
        cases.append((ranges, a, b))
    check = 0
    for call in range(1000000):
        ranges, left, right = cases[(check * 7 + call) % 1000]
        check = (check * 31 + (2 if is_covered(ranges, left, right) else 1)) % 1000000007
    print(f"1000000 calls: checksum {check}")


main()
