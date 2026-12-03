# LeetCode #3275 -- the bench, in Python, the same as obstacles.kara: a max-heap (heapq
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


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 200000 obstacles, the constraints' most, coordinates from -10^9 to
    # 10^9, queried with k = 1, 10, 100, 1000, 10^4 and 10^5, 6 rounds,
    # all drawn before any is answered
    seed = [3275]
    queries = []
    for _ in range(200000):
        a = next_random(seed)
        b = next_random(seed)
        x = (a * 32768 + b) % 2000000001 - 1000000000
        a = next_random(seed)
        b = next_random(seed)
        y = (a * 32768 + b) % 2000000001 - 1000000000
        queries.append([x, y])
    total = 0
    check = 0
    for _ in range(6):
        for k in [1, 10, 100, 1000, 10000, 100000]:
            for r in results_array(queries, k):
                total += r
                check = (check * 31 + r + 1) % 1000000007
    print(f"200000 obstacles, 6 values of k, 6 rounds: result sum {total}, checksum {check}")


main()
