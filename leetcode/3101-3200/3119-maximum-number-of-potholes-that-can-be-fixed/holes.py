# LeetCode #3119 -- the ★ arm's mirror: the runs of potholes counted by
# length, then taken longest first, each fixed whole while it fits and the
# first that does not fixed as far as the money left goes.


def max_potholes(road, budget):
    n = len(road)
    runs = [0] * (n + 1)
    length = 0
    for c in road:
        if c == 'x':
            length += 1
        elif length > 0:
            runs[length] += 1
            length = 0
    if length > 0:
        runs[length] += 1
    left = budget
    fixed = 0
    for k in range(n, 0, -1):
        count = runs[k]
        while count > 0 and left > 1:
            take = min(k, left - 1)
            fixed += take
            left -= take + 1
            count -= 1
    return fixed


seed = 3119


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def road(n, holes):
    return "".join('x' if next_random() % 10 < holes else '.' for _ in range(n))


def main():
    print(f"{max_potholes('..', 5)} {max_potholes('..xxxxx', 4)} {max_potholes('x.x.xxx...x', 14)}")
    wide = road(100000, 7)
    print(f"{max_potholes(wide, 1000)} {max_potholes(wide, 30000)} {max_potholes(wide, 100001)}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 40
        holes = next_random() % 11
        r = road(n, holes)
        budget = 1 + next_random() % 30
        fixed = max_potholes(r, budget)
        total += fixed
        check = (check * 31 + fixed) % 1000000007
    print(f"20000 random roads: pothole sum {total}, checksum {check}")


main()
