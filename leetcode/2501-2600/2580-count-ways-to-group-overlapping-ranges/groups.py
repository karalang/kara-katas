# LeetCode #2580: Count Ways to Group Overlapping Ranges -- the ★ arm's
# sweep over the ranges sorted by start, mirrored; prints what
# groups.kara prints.

MOD = 1000000007


def count_ways(ranges):
    ways = 1
    reach = -1
    for start, end in sorted(ranges):
        if start > reach:
            ways = ways * 2 % MOD
        reach = max(reach, end)
    return ways


seed = 2580


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(ranges):
    return "[" + ", ".join(f"({a}, {b})" for a, b in ranges) + "]"


def main():
    fixed = [[(6, 10), (5, 15)], [(1, 3), (10, 20), (2, 5), (4, 8)], [(1, 1)],
             [(0, 0), (1, 1), (2, 2)], [(1, 3), (3, 5), (6, 6)], [(5, 9), (0, 1000000000), (7, 7)]]
    for ranges in fixed:
        print(f"{show(ranges)} -> {count_ways(ranges)}")
    for count, most, top, span in [(2000, 12, 40, 6), (20, 1000, 1000000000, 1000000)]:
        total = check = 0
        for _ in range(count):
            n = next_random() % most + 1
            ranges = []
            for _ in range(n):
                hi = next_random()
                start = (hi * 32768 + next_random()) % top
                ranges.append((start, min(start + next_random() * 32768 % span, top)))
            ways = count_ways(ranges)
            total += ways
            check = (check * 31 + ways) % 1000000007
        print(f"{count} sets of up to {most} ranges to {top}: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
