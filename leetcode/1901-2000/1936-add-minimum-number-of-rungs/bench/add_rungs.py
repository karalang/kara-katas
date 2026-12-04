# bench: LeetCode #1936 Add Minimum Number of Rungs, the ★ arm in Python.
# The same workload as add_rungs.kara.


def add_rungs(rungs, dist):
    below = 0
    added = 0
    for r in rungs:
        added += (r - below - 1) // dist
        below = r
    return added


seed = 1936


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    ladders = []
    for _ in range(10):
        rungs = []
        top = 0
        for _ in range(100000):
            top += 1 + next_random() % 19999
            rungs.append(top)
        ladders.append(rungs)
    check = 0
    for _ in range(1000):
        dist = 1 + check % 10000
        check = (check * 31 + add_rungs(ladders[check % 10], dist) + 1) % 1000000007
    print(f"1000 calls: checksum {check}")


main()
