# LeetCode #3375 -- the bench in Python, the ★ arm: a value below k means it
# cannot be done; otherwise every distinct value above k takes one
# operation, so the answer is how many there are, counted in a set.


def min_operations(nums, k):
    if any(x < k for x in nums):
        return -1
    above = set(x for x in nums if x > k)
    return len(above)


# ---- the bench ---------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 100 values from 51 to 100, the constraints' most, drawn once; then
    # 1000000 rounds, the r-th setting one value anew from 51 to 100 and
    # answering with k = 1 + r % 50, or 50 more than that half the time,
    # when most rounds answer -1
    seed = [3375]
    nums = [51 + next_random(seed) % 50 for _ in range(100)]
    total = 0
    check = 0
    for r in range(1000000):
        nums[r % 100] = 51 + next_random(seed) % 50
        k = 1 + r % 50 + (next_random(seed) % 2) * 50
        got = min_operations(nums, k)
        total += got
        check = (check * 31 + got + 1) % 1000000007
    print(f"1000000 rounds over 100 values: sum {total}, checksum {check}")


main()
