# LeetCode #3362 -- the ★ arm in Python: a sweep from the left, the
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


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_queries(seed, n, count):
    queries = []
    for _ in range(count):
        a = next_random(seed) % n
        b = next_random(seed) % n
        queries.append([min(a, b), max(a, b)])
    return queries


def main():
    # LeetCode's three examples and three more: nothing to clear, one
    # query just enough, and two short queries that one long one replaces
    examples = [
        ([2, 0, 2], [[0, 2], [0, 2], [1, 1]]),
        ([1, 1, 1, 1], [[1, 3], [0, 2], [1, 3], [1, 2]]),
        ([1, 2, 3, 4], [[0, 3]]),
        ([0, 0], [[0, 1], [1, 1]]),
        ([1], [[0, 0]]),
        ([1, 1], [[0, 0], [1, 1], [0, 1]]),
    ]
    print(f"[{', '.join(str(max_removal(nums, queries)) for nums, queries in examples)}]")
    # 10^5 values and 10^5 queries, the constraints' most: all 1s under
    # queries over everything; random ranges with values to 3, none above
    # its place's reach; and the same with one place raised past it
    seed = [3362]
    n = 100000
    ones = [1] * n
    wholes = [[0, n - 1]] * n
    ranges = random_queries(seed, n, n)
    delta = [0] * (n + 1)
    for l, r in ranges:
        delta[l] += 1
        delta[r + 1] -= 1
    full = []
    reach = 0
    for i in range(n):
        reach += delta[i]
        full.append(reach)
    small = [next_random(seed) % (min(3, full[i]) + 1) for i in range(n)]
    over = small[:]
    at = next_random(seed) % n
    over[at] = full[at] + 1
    big = [max_removal(ones, wholes), max_removal(small, ranges), max_removal(over, ranges)]
    print(f"[{', '.join(str(b) for b in big)}]")
    # 2000 random arrays of 1 to 30 values from 0 to a top of 0 to 4,
    # each with 1 to 20 random ranges
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 30
        top = next_random(seed) % 5
        nums = [next_random(seed) % (top + 1) for _ in range(n)]
        queries = random_queries(seed, n, 1 + next_random(seed) % 20)
        got = max_removal(nums, queries)
        total += got
        check = (check * 31 + got + 1) % 1000000007
    print(f"2000 random arrays: sum {total}, checksum {check}")


main()
