# LeetCode #3287 -- mirror of sequence.kara: before[i][j][v], some j of
# the first i values OR to v; after[i][j][v], some j of the values from
# i on do; the answer is the largest v xor w over every split i.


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


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    cases = [([2, 6, 7], 1), ([4, 2, 5, 6, 7], 2), ([1, 2], 1), ([5, 5, 5, 5], 2), ([1, 2, 4, 8, 16, 32], 3)]
    print("[" + ", ".join(str(max_value(nums, k)) for nums, k in cases) + "]")
    seed = 3287
    big = [next_random() % 128 for _ in range(400)]
    sparse = [1 << (next_random() % 7) for _ in range(400)]
    print(f"{max_value(big, 1)} {max_value(big, 50)} {max_value(big, 200)} {max_value(sparse, 3)}")
    total = 0
    check = 0
    for _ in range(2000):
        n = 2 + next_random() % 11
        nums = [next_random() % 16 for _ in range(n)]
        k = 1 + next_random() % (n // 2)
        value = max_value(nums, k)
        total += value
        check = (check * 31 + value) % 1000000007
    print(f"2000 random arrays: value sum {total}, checksum {check}")


main()
