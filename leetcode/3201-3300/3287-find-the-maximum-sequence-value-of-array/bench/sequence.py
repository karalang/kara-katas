# LeetCode #3287 -- the bench, in Python, the same as sequence.kara:
# before[i][j][v], some j of the first i values OR to v; after[i][j][v],
# some j of the values from i on do; the answer is the largest v xor w
# over every split i.


def max_value(nums, k):
    n = len(nums)
    before = [None] * (n + 1)
    after = [None] * (n + 1)
    before[0] = [[False] * 128 for _ in range(k + 1)]
    before[0][0][0] = True
    for i in range(n):
        nxt = [row[:] for row in before[i]]
        for j in range(k):
            for v in range(128):
                if before[i][j][v]:
                    nxt[j + 1][v | nums[i]] = True
        before[i + 1] = nxt
    after[n] = [[False] * 128 for _ in range(k + 1)]
    after[n][0][0] = True
    for i in range(n - 1, -1, -1):
        nxt = [row[:] for row in after[i + 1]]
        for j in range(k):
            for v in range(128):
                if after[i + 1][j][v]:
                    nxt[j + 1][v | nums[i]] = True
        after[i] = nxt
    best = 0
    for i in range(k, n - k + 1):
        for v in range(128):
            if before[i][k][v]:
                for w in range(128):
                    if after[i][k][w]:
                        best = max(best, v ^ w)
    return best


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 6 arrays of 400 values below 2^7, the constraints' most, all drawn
    # before any is answered; asked with k = 200, 175, 150, 125, 100 and 75
    seed = [3287]
    arrays = [[next_random(seed) % 128 for _ in range(400)] for _ in range(6)]
    total = 0
    check = 0
    for nums, k in zip(arrays, (200, 175, 150, 125, 100, 75)):
        value = max_value(nums, k)
        total += value
        check = (check * 31 + value) % 1000000007
    print(f"6 arrays of 400 values: value sum {total}, checksum {check}")


main()
