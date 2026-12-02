# LeetCode #2561 bench, Python: the ★ arm (a dict of each cost's balance,
# then the cheapest half of the moving fruits paid for) over 50 pairs of
# baskets of 20000 fruits, 3 passes.


def min_cost(basket1, basket2):
    balance = {}
    for x in basket1:
        balance[x] = balance.get(x, 0) + 1
    for x in basket2:
        balance[x] = balance.get(x, 0) - 1
    cheapest = min(min(basket1), min(basket2))
    moving = []
    for cost, surplus in balance.items():
        if surplus % 2 != 0:
            return -1
        moving.extend([cost] * (abs(surplus) // 2))
    moving.sort()
    return sum(min(x, 2 * cheapest) for x in moving[: len(moving) // 2])


seed = 2561


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    a = next_random()
    return a * 32768 + next_random()


pool = [wide_random() % 1000000000 + 1 for _ in range(2000)]
pairs = []
for _ in range(50):
    all_ = []
    for _ in range(20000):
        cost = pool[next_random() % 2000]
        all_ += [cost, cost]
    for i in range(39999, 0, -1):
        j = wide_random() % (i + 1)
        all_[i], all_[j] = all_[j], all_[i]
    pairs.append((all_[:20000], all_[20000:]))
n = len(pairs)
check = 0
for p in range(3):
    for b1, b2 in pairs:
        for _ in range(500):
            i = next_random() % 20000
            j = next_random() % 20000
            b1[i], b2[j] = b2[j], b1[i]
    start = check % n
    for i in range(n):
        b1, b2 = pairs[(start + i) % n]
        a = min_cost(b1, b2)
        check = (check * 31 + a + p) % 1000000007
print(f"3 passes over 50 pairs of 20000 fruits: checksum {check}")
