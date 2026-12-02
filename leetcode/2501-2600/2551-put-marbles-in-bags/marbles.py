# LeetCode #2551: Put Marbles in Bags -- Python mirror of the ★ arm
# (marbles.kara): the neighbour sums sorted, the k - 1 largest less the
# k - 1 smallest.


def put_marbles(weights, k):
    pairs = []
    for i in range(len(weights) - 1):
        pairs.append(weights[i] + weights[i + 1])
    pairs.sort()
    m = len(pairs)
    diff = 0
    for c in range(k - 1):
        diff += pairs[m - 1 - c] - pairs[c]
    return diff


seed = 2551


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    a = next_random()
    return a * 32768 + next_random()


fixed = [
    ([1, 3, 5, 1], 2),
    ([1, 3], 2),
    ([5], 1),
    ([4, 4, 4, 4], 3),
    ([1, 2, 3, 4, 5], 5),
    ([1000000000, 1, 1000000000, 1, 1000000000], 3),
    ([7, 1, 9, 3, 8, 2], 1),
]
for weights, k in fixed:
    print(f"[{', '.join(map(str, weights))}], k = {k} -> {put_marbles(weights, k)}")
for count, most, top in [(2000, 8, 20), (20, 60, 1000000000)]:
    total = 0
    check = 0
    for _ in range(count):
        n = next_random() % most + 1
        k = next_random() % n + 1
        weights = [wide_random() % top + 1 for _ in range(n)]
        answer = put_marbles(weights, k)
        total += answer
        check = (check * 31 + answer % 1000000007) % 1000000007
    print(f"{count} cases of up to {most} weights: total {total}, checksum {check}")
