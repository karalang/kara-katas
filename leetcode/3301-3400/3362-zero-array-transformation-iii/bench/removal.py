# LeetCode #3362 -- the bench in Python, the ★ arm: a sweep from the left, the
# queries that have begun waiting in a heap by where they end, largest
# first. A place short of its value takes in the waiting query that
# reaches furthest, as it helps the most places to come; if none
# reaches the place, it cannot be cleared. The queries never taken in
# can all be removed.
import heapq


def max_removal(nums, queries):
    n = len(nums)
    order = sorted(queries)
    waiting = []
    ends = [0] * (n + 1)
    reach = 0
    used = 0
    j = 0
    for i in range(n):
        reach -= ends[i]
        while j < len(order) and order[j][0] == i:
            heapq.heappush(waiting, -order[j][1])
            j += 1
        while reach < nums[i]:
            if not waiting or -waiting[0] < i:
                return -1
            end = -heapq.heappop(waiting)
            reach += 1
            ends[end + 1] += 1
            used += 1
    return len(queries) - used


# ---- the bench ----------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 10^5 random ranges over 10^5 places, the constraints' most, drawn
    # once; then 28 rounds, the r-th with each place's value (i + r) % 4,
    # none above the place's reach
    seed = [3362]
    n = 100000
    queries = []
    for _ in range(n):
        a = next_random(seed) % n
        b = next_random(seed) % n
        queries.append([min(a, b), max(a, b)])
    delta = [0] * (n + 1)
    for l, r in queries:
        delta[l] += 1
        delta[r + 1] -= 1
    full = []
    reach = 0
    for i in range(n):
        reach += delta[i]
        full.append(reach)
    total = 0
    check = 0
    for r in range(28):
        nums = [min((i + r) % 4, full[i]) for i in range(n)]
        got = max_removal(nums, queries)
        total += got
        check = (check * 31 + got + 1) % 1000000007
    print(f"28 rounds over 100000 ranges: sum {total}, checksum {check}")


main()
