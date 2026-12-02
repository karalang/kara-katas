# LeetCode #2551: Put Marbles in Bags -- Python twin of
# bench/marbles.kara: the ★ arm, the neighbour sums sorted and the k - 1
# largest less the k - 1 smallest.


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


arrays = [[wide_random() % 1000000000 + 1 for _ in range(100000)] for _ in range(5)]
n = len(arrays)
check = 0
for p in range(10):
    start = check % n
    k = p * 9973 + 1
    for i in range(n):
        a = put_marbles(arrays[(start + i) % n], k)
        check = (check * 31 + a % 1000000007 + p) % 1000000007
print(f"10 passes over 5 arrays of 100000 weights: checksum {check}")
