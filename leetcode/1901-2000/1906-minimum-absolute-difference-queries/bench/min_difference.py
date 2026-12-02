# LeetCode #1906: Minimum Absolute Difference Queries --
# the bench in Python: the ★ arm over 20 calls, as min_difference.kara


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


def main():
    seed = [1906]
    nums = [1 + next_random(seed) % 100 for _ in range(100000)]
    sets = []
    for _ in range(8):
        s = []
        for _ in range(20000):
            l = next_random(seed) % 99000
            s.append([l, l + next_random(seed) % 1000])
        sets.append(s)
    check = 0
    for i in range(20):
        for a in min_difference(nums, sets[(check + i) % 8]):
            check = (check * 31 + a + 1) % 1000000007
    print(f"20 calls: checksum {check}")


main()
