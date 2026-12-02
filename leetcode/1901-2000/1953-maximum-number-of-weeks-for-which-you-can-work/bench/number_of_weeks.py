# LeetCode #1953 bench: ten lists of 10^5 projects built once, five of
# random sizes up to 10^9 and five of sizes up to 100 with one of 10^9
# among them, then 1000 calls of the ★ arm, each on the list the checksum
# so far picks.


def number_of_weeks(milestones):
    # only the largest project can strand milestones
    total = 0
    largest = 0
    for m in milestones:
        total += m
        if m > largest:
            largest = m
    rest = total - largest
    return total if largest <= rest + 1 else 2 * rest + 1


seed = 1953


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    lists = []
    for k in range(10):
        top = 1000000000 if k % 2 == 0 else 100
        m = []
        for _ in range(100000):
            a = next_random()
            b = next_random()
            m.append(1 + (a * 32768 + b) % top)
        if k % 2 == 1:
            m[k * 1000] = 1000000000
        lists.append(m)
    check = 0
    for _ in range(1000):
        check = (check * 31 + number_of_weeks(lists[check % 10])) % 1000000007
    print(f"1000 calls: checksum {check}")


main()
