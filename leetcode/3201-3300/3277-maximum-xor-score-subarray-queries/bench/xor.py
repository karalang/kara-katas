# LeetCode #3277 -- the bench, in Python, the same as xor.kara:
# score[i][j] = score[i][j-1] ^ score[i+1][j], best[i][j] the largest of
# score[i][j], best[i][j-1] and best[i+1][j]; each query one lookup.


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


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 4 arrays of 2000 values below 2^31, the constraints' most, each
    # with 100000 random queries, all drawn before any is answered
    seed = [3277]
    arrays = []
    asked = []
    for _ in range(4):
        arrays.append([next_random(seed) * 65536 + next_random(seed) for _ in range(2000)])
        qs = []
        for _ in range(100000):
            a = next_random(seed) % 2000
            b = next_random(seed) % 2000
            qs.append([min(a, b), max(a, b)])
        asked.append(qs)
    total = 0
    check = 0
    for r in range(4):
        for x in maximum_subarray_xor(arrays[r], asked[r]):
            total += x
            check = (check * 31 + x) % 1000000007
    print(f"4 arrays of 2000 values, 100000 queries each: answer sum {total}, checksum {check}")


main()
