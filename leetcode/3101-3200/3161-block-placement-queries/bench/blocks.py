# LeetCode #3161 -- the ★ arm in Python: the obstacles in order (a
# bisect-kept list standing in for the SortedMap) with a sentinel at 0,
# and a max segment tree over the line holding at each obstacle the gap
# back to the one before it.
from bisect import bisect_right, insort


def set_gap(tree, size, at, gap):
    i = at + size
    tree[i] = gap
    while i > 1:
        i //= 2
        tree[i] = max(tree[2 * i], tree[2 * i + 1])


def largest_gap(tree, size, last):
    lo = size
    hi = last + size + 1
    best = 0
    while lo < hi:
        if lo % 2 == 1:
            best = max(best, tree[lo])
            lo += 1
        if hi % 2 == 1:
            hi -= 1
            best = max(best, tree[hi])
        lo //= 2
        hi //= 2
    return best


def get_results(queries):
    reach = max(q[1] for q in queries)
    size = 1
    while size <= reach:
        size *= 2
    tree = [0] * (2 * size)
    obstacles = [0]
    answer = []
    for q in queries:
        x = q[1]
        k = bisect_right(obstacles, x)
        prev = obstacles[k - 1]
        if q[0] == 1:
            set_gap(tree, size, x, x - prev)
            if k < len(obstacles):
                nxt = obstacles[k]
                set_gap(tree, size, nxt, nxt - x)
            insort(obstacles, x)
        else:
            answer.append(max(largest_gap(tree, size, prev), x - prev) >= q[2])
    return answer


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw(top, seed):
    a = next_random(seed)
    b = next_random(seed)
    return (a * 32768 + b) % top


def queries_for(q, reach, builds, widest, seed):
    free = list(range(1, reach + 1))
    for i in range(len(free) - 1, 0, -1):
        j = draw(i + 1, seed)
        free[i], free[j] = free[j], free[i]
    queries = []
    for k in range(q):
        if k > 0 and free and draw(builds, seed) == 0:
            queries.append([1, free.pop()])
        else:
            x = 1 + draw(reach, seed)
            sz = 1 + draw(widest, seed)
            queries.append([2, x, sz])
    return queries


def main():
    seed = [3161]
    cases = [queries_for(150000, 50000, builds, widest, seed) for builds, widest in [(3, 50000), (4, 1000), (8, 100), (40, 10)]]
    fit = 0
    check = 0
    for queries in cases:
        for i, a in enumerate(get_results(queries)):
            if a:
                fit += 1
                check = (check * 31 + i + 1) % 1000000007
    print(f"4 runs of 150000 queries: {fit} fit, checksum {check}")


main()
