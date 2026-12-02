# LeetCode #2561: Rearranging Fruits -- Python mirror of the ★ arm
# (fruits.kara): count each cost over both baskets, then pay for the
# cheapest half of the fruits that must move, each at the lesser of its
# cost and twice the cheapest fruit.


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


def baskets(n, pool, paired):
    all_ = []
    if paired:
        for _ in range(n):
            cost = pool[next_random() % len(pool)]
            all_ += [cost, cost]
    else:
        for _ in range(2 * n):
            all_.append(pool[next_random() % len(pool)])
    for i in range(2 * n - 1, 0, -1):
        j = next_random() % (i + 1)
        all_[i], all_[j] = all_[j], all_[i]
    return all_[:n], all_[n:]


fixed = [
    ([4, 2, 2, 2], [1, 4, 1, 2]),
    ([2, 3, 4, 1], [3, 2, 5, 1]),
    ([5], [5]),
    ([1, 1], [2, 2]),
    ([100, 100, 7], [200, 200, 7]),
    ([3, 3, 3, 3], [1, 1, 3, 3]),
    ([1000000000, 1000000000], [999999999, 999999999]),
]
show = lambda v: "[" + ", ".join(map(str, v)) + "]"
for b1, b2 in fixed:
    print(f"{show(b1)}, {show(b2)} -> {min_cost(b1, b2)}")
for count, most, kinds, top in [(2000, 6, 6, 6), (20, 1000, 50, 1000000000)]:
    pool = list(range(1, top + 1)) if kinds == top else [wide_random() % top + 1 for _ in range(kinds)]
    total = 0
    check = 0
    for c in range(count):
        n = next_random() % most + 1
        b1, b2 = baskets(n, pool, c % 4 != 3)
        answer = min_cost(b1, b2)
        total += answer
        check = (check * 31 + answer + 1) % 1000000007
    print(f"{count} cases of up to {most} fruits: total {total}, checksum {check}")
