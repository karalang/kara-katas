# LeetCode #3364 -- the bench in Python, the ★ arm: prefix sums, so every subarray's
# sum is one difference; each start tried with each length from l to r
# that fits, and the least sum above 0 kept.


def minimum_sum_subarray(nums, l, r):
    n = len(nums)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + nums[i]
    best = -1
    for i in range(n):
        for length in range(l, r + 1):
            if i + length > n:
                break
            s = prefix[i + length] - prefix[i]
            if s > 0 and (best == -1 or s < best):
                best = s
    return best


# ---- the bench ---------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 100 values from -1000 to 1000, the constraints' most, drawn once;
    # then 10000 rounds, the k-th setting one value and answering with l =
    # 1 + k % 20 and r = 100 - k % 30
    seed = [3364]
    n = 100
    nums = [next_random(seed) % 2001 - 1000 for _ in range(n)]
    total = 0
    check = 0
    for k in range(10000):
        nums[k * 37 % n] = k * 7919 % 2001 - 1000
        got = minimum_sum_subarray(nums, 1 + k % 20, n - k % 30)
        total += got
        check = (check * 31 + got + 1) % 1000000007
    print(f"10000 rounds over 100 values: sum {total}, checksum {check}")


main()
