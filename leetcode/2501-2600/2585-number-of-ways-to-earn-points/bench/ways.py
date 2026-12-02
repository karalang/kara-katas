# LeetCode #2585: Number of Ways to Earn Points -- the ★ arm in Python,
# benched: the same bounded knapsack and the same workload as ways.kara.

MOD = 1000000007


def ways_to_reach_target(target, types):
    ways = [0] * (target + 1)
    ways[0] = 1
    for count, marks in types:
        for t in range(target, 0, -1):
            j = 1
            while j <= count and j * marks <= t:
                ways[t] = (ways[t] + ways[t - j * marks]) % MOD
                j += 1
    return ways[target]


seed = 2585


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw():
    c = next_random() % 50 + 1
    return (c, next_random() % 50 + 1)


def main():
    sets = [[draw() for _ in range(50)] for _ in range(4)]
    count = len(sets)
    check = 0
    for p in range(10):
        for s in range(count):
            at = next_random() % 50
            sets[s][at] = draw()
        start = check % count
        for i in range(count):
            target = next_random() % 501 + 500
            check = (check * 31 + ways_to_reach_target(target, sets[(start + i) % count]) + p) % 1000000007
    print(f"10 passes over 4 sets of 50 types, targets to 1000: checksum {check}")


main()
