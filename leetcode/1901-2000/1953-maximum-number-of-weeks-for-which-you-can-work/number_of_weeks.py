# LeetCode #1953: Maximum Number of Weeks for Which You Can Work -- the ★ arm in Python


def number_of_weeks(milestones):
    # only the largest project can strand milestones
    total = 0
    largest = 0
    for m in milestones:
        total += m
        largest = max(largest, m)
    rest = total - largest
    return total if largest <= rest + 1 else 2 * rest + 1


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    print(number_of_weeks([1, 2, 3]), number_of_weeks([5, 2, 1]))
    print(number_of_weeks([1]), number_of_weeks([10]), number_of_weeks([3, 3]), number_of_weeks([1, 1, 10]), number_of_weeks([5, 5, 11]))
    seed = 1953
    full = [1000000000] * 100000
    lone = [1] * 100000
    lone[50000] = 1000000000
    rnd = []
    for _ in range(100000):
        a = next_random()
        b = next_random()
        rnd.append(1 + (a * 32768 + b) % 1000000000)
    print(f"the most: {number_of_weeks(full)} {number_of_weeks(lone)} {number_of_weeks(rnd)}")
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 6
        m = [1 + next_random() % 12 for _ in range(n)]
        if next_random() % 2 == 0:
            m[0] = sum(m) + next_random() % 5
        check = (check * 31 + number_of_weeks(m)) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
