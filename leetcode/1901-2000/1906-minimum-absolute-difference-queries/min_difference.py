# LeetCode #1906: Minimum Absolute Difference Queries --
# the ★ arm in Python


def min_difference(nums, queries):
    n = len(nums)
    before = [[0] * 101 for _ in range(n + 1)]
    for i in range(n):
        before[i + 1] = before[i][:]
        before[i + 1][nums[i]] += 1
    answers = []
    for l, r in queries:
        best = -1
        last = 0
        for v in range(1, 101):
            if before[r + 1][v] > before[l][v]:
                if last > 0 and (best < 0 or v - last < best):
                    best = v - last
                last = v
        answers.append(best)
    return answers


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_queries(n, q, seed):
    out = []
    for _ in range(q):
        a = next_random(seed) % n
        b = next_random(seed) % n
        out.append([min(a, b), max(a, b)])
    return out


def fold(answers):
    c = 0
    for a in answers:
        c = (c * 31 + a + 1) % 1000000007
    return c


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    first = min_difference([1, 3, 4, 8], [[0, 1], [1, 2], [2, 3], [0, 3]])
    second = min_difference([4, 5, 2, 2, 7, 10], [[2, 3], [0, 2], [0, 5], [3, 5]])
    print(f"{show(first)} {show(second)}")
    edges = [
        min_difference([5, 5], [[0, 1]]),
        min_difference([1, 100], [[0, 1], [1, 1]]),
        min_difference([7, 7, 7, 7], [[0, 3], [1, 2]]),
        min_difference([9, 20, 40, 9], [[0, 3], [1, 2], [0, 0]]),
        min_difference([100, 1, 100], [[0, 2], [0, 1]]),
    ]
    print(" ".join(show(e) for e in edges))
    seed = [1906]
    wild = [1 + next_random(seed) % 100 for _ in range(100000)]
    ranges = random_queries(100000, 20000, seed)
    ones = [[i * 5, i * 5] for i in range(20000)]
    ends = [1 if i % 2 == 0 else 100 for i in range(100000)]
    whole = [[0, 99999]] * 20000
    a = min_difference(wild, ranges)
    b = min_difference(wild, ones)
    c = min_difference(ends, whole)
    print(f"the most: {fold(a)} {sum(1 for x in b if x == -1)} {c[0]} {c[19999]}")
    none = 0
    check = 0
    for _ in range(3000):
        n = 2 + next_random(seed) % 9
        nums = [1 + next_random(seed) % 12 for _ in range(n)]
        q = 1 + next_random(seed) % 6
        queries = random_queries(n, q, seed)
        for a in min_difference(nums, queries):
            if a == -1:
                none += 1
            check = (check * 31 + a + 1) % 1000000007
    print(f"3000 random cases: {none} ranges of one value, checksum {check}")


main()
