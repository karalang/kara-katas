# LeetCode #2580: Count Ways to Group Overlapping Ranges -- the ★ arm's
# sweep over the ranges sorted by start, benched; mirrors groups.kara.

MOD = 1000000007


def count_ways(ranges):
    ways = 1
    reach = -1
    for start, end in sorted(ranges):
        if start > reach:
            ways = ways * 2 % MOD
        if end > reach:
            reach = end
    return ways


seed = 2580


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw():
    hi = next_random()
    start = (hi * 32768 + next_random()) % 1000000000
    return (start, min(start + next_random() * 32768 % 20000, 1000000000))


def main():
    sets = [[draw() for _ in range(50000)] for _ in range(20)]
    count = len(sets)
    check = 0
    for p in range(10):
        for s in range(count):
            at = next_random() % 50000
            sets[s][at] = draw()
        start = check % count
        for i in range(count):
            check = (check * 31 + count_ways(sets[(start + i) % count]) + p) % 1000000007
    print(f"10 passes over 20 sets of 50000 ranges: checksum {check}")


main()
