# LeetCode #3301 -- Python mirror of towers.kara: the heights sorted from
# the top, each tower taking its own limit or one less than the tower
# before it, whichever is lower, and -1 once a tower has no height left.

INT_MAX = 9223372036854775807


def maximum_total_sum(maximum_height):
    heights = sorted(maximum_height)
    heights.reverse()
    total = 0
    cap = INT_MAX
    for h in heights:
        cap = min(cap - 1, h)
        if cap <= 0:
            return -1
        total += cap
    return total


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    global seed
    examples = [[2, 3, 4, 3], [15, 10], [2, 2, 1], [1], [1000000000, 1000000000]]
    print(show([maximum_total_sum(heights) for heights in examples]))
    seed = 3301
    wide = [1 + (next_random() * 32768 + next_random()) % 1000000000 for _ in range(100000)]
    tall = [1000000000 for _ in range(100000)]
    low = [1 + (next_random() * 32768 + next_random()) % 100000 for _ in range(100000)]
    print(show([maximum_total_sum(wide), maximum_total_sum(tall), maximum_total_sum(low)]))
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random() % 8
        heights = [1 + next_random() % 8 for _ in range(n)]
        best = maximum_total_sum(heights)
        total += best
        check = (check * 31 + best + 1) % 1000000007
    print(f"2000 random arrays: best sum {total}, checksum {check}")


main()
