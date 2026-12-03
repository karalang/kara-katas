# LeetCode #3275 -- Python mirror of obstacles.kara: a max-heap (heapq
# on negated distances) holding the k nearest distances so far; once
# there are k, the largest held is the k-th nearest.
import heapq


def results_array(queries, k):
    nearest = []
    results = []
    for x, y in queries:
        heapq.heappush(nearest, -(abs(x) + abs(y)))
        if len(nearest) > k:
            heapq.heappop(nearest)
        results.append(-nearest[0] if len(nearest) == k else -1)
    return results


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def fold(v):
    h = 0
    for x in v:
        h = (h * 31 + x + 1) % 1000000007
    return h


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    print(show(results_array([[1, 2], [3, 4], [2, 3], [-3, 0]], 2)))
    print(show(results_array([[5, 5], [4, 4], [3, 3]], 1)))
    print(show(results_array([[0, 1], [-1, 0]], 3)))
    seed = [3275]
    big = []
    for _ in range(200000):
        a = next_random(seed)
        b = next_random(seed)
        x = (a * 32768 + b) % 2000000001 - 1000000000
        a = next_random(seed)
        b = next_random(seed)
        y = (a * 32768 + b) % 2000000001 - 1000000000
        big.append([x, y])
    print(f"{fold(results_array(big, 1))} {fold(results_array(big, 1000))} {fold(results_array(big, 100000))}")
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 30
        k = 1 + next_random(seed) % 10
        queries = []
        for _ in range(n):
            x = next_random(seed) % 21 - 10
            y = next_random(seed) % 21 - 10
            queries.append([x, y])
        check = (check * 31 + fold(results_array(queries, k))) % 1000000007
    print(f"2000 random runs: checksum {check}")


main()
