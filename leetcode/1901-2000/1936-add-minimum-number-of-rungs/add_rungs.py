# LeetCode #1936: Add Minimum Number of Rungs -- the ★ arm in Python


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
    print(add_rungs([1, 3, 5, 10], 2), add_rungs([3, 6, 8, 10], 3), add_rungs([3, 4, 6, 7], 2))
    print(add_rungs([1], 1), add_rungs([1000000000], 1), add_rungs([5], 2), add_rungs([2, 4, 6], 2), add_rungs([1000000000], 1000000000))
    rungs = []
    top = 0
    for _ in range(100000):
        top += 1 + next_random() % 19999
        rungs.append(top)
    print(f"the most, to {top}: {add_rungs(rungs, 1)} {add_rungs(rungs, 1000)} {add_rungs(rungs, 1000000000)}")
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 8
        rs = []
        at = 0
        for _ in range(n):
            at += 1 + next_random() % 20
            rs.append(at)
        dist = 1 + next_random() % 6
        check = (check * 31 + add_rungs(rs, dist) + 1) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
