# LeetCode #2653: Sliding Subarray Beauty -- the ★ arm in Python,
# benched: a count of each value from -50 to -1 kept as the window
# slides, the counts walked up from -50 until x negatives have been
# passed, and the same workload as beauty.kara.

seed = 2653


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def get_subarray_beauty(nums, k, x):
    count = [0] * 50
    out = []
    for i in range(len(nums)):
        if nums[i] < 0:
            count[nums[i] + 50] += 1
        if i >= k and nums[i - k] < 0:
            count[nums[i - k] + 50] -= 1
        if i >= k - 1:
            seen = 0
            beauty = 0
            for j in range(50):
                seen += count[j]
                if seen >= x:
                    beauty = j - 50
                    break
            out.append(beauty)
    return out


def main():
    n = 100000
    nums = [next_random() % 101 - 50 for _ in range(n)]
    check = 0
    for p in range(200):
        for _ in range(100):
            hi = next_random()
            i = (hi * 32768 + next_random()) % n
            nums[i] = next_random() % 101 - 50
        x = next_random() % 500 + 1
        total = sum(get_subarray_beauty(nums, 1000, x))
        check = (check * 1009 - total + p) % 1000000007
    print(f"200 passes over 100000 numbers: checksum {check}")


main()
