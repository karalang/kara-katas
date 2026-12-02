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


def main():
    count, n = 10, 1000000
    roads = []
    for r in range(count):
        holes = 1 + r % 9
        roads.append("".join('x' if next_random() % 10 < holes else '.' for _ in range(n)))
    check = 0
    for road in roads:
        for budget in [1000, 100000, 700000]:
            check = (check * 31 + max_potholes(road, budget)) % 1000000007
    print(f"{count} roads of {n} places at three budgets: checksum {check}")


main()
