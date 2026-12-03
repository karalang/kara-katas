# LeetCode #3277 -- mirror of xor.kara: score[i][j] = score[i][j-1] ^
# score[i+1][j], best[i][j] the largest of score[i][j], best[i][j-1] and
# best[i+1][j]; each query one lookup.


def maximum_subarray_xor(nums, queries):
    n = len(nums)
    score = [[0] * n for _ in range(n)]
    best = [[0] * n for _ in range(n)]
    for i in range(n - 1, -1, -1):
        score[i][i] = nums[i]
        best[i][i] = nums[i]
        for j in range(i + 1, n):
            score[i][j] = score[i][j - 1] ^ score[i + 1][j]
            best[i][j] = max(score[i][j], max(best[i][j - 1], best[i + 1][j]))
    return [best[q[0]][q[1]] for q in queries]


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def fold(v):
    h = 0
    for x in v:
        h = (h * 31 + x) % 1000000007
    return h


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    global seed
    print(show(maximum_subarray_xor([2, 8, 4, 32, 16, 1], [[0, 2], [1, 4], [0, 5]])))
    print(show(maximum_subarray_xor([0, 7, 3, 2, 8, 5, 1], [[0, 3], [1, 5], [2, 4], [2, 6], [5, 6]])))
    print(show(maximum_subarray_xor([5], [[0, 0]])))
    seed = 3277
    nums = []
    for _ in range(500):
        a = next_random()
        b = next_random()
        nums.append(a * 65536 + b)
    queries = []
    for _ in range(100000):
        a = next_random() % 500
        b = next_random() % 500
        queries.append([min(a, b), max(a, b)])
    answers = maximum_subarray_xor(nums, queries)
    print(f"100000 queries on 500 values: answer sum {sum(answers)}, checksum {fold(answers)}")
    check = 0
    for _ in range(1000):
        n = 1 + next_random() % 12
        small = [next_random() % 16 for _ in range(n)]
        allq = [[l, r] for l in range(n) for r in range(l, n)]
        check = (check * 31 + fold(maximum_subarray_xor(small, allq))) % 1000000007
    print(f"1000 random arrays, every query: checksum {check}")


main()
