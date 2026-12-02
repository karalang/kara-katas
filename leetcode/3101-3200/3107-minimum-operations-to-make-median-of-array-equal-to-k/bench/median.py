# LeetCode #3107 bench -- the ★ arm's mirror: sorted, the median at n // 2
# rises to k with every value above it still below k, or falls to k
# with every value below it still above k.


def min_operations_to_make_median_k(nums, k):
    s = sorted(nums)
    middle = len(s) // 2
    ops = 0
    if s[middle] < k:
        i = middle
        while i < len(s) and s[i] < k:
            ops += k - s[i]
            i += 1
    else:
        i = middle
        while i >= 0 and s[i] > k:
            ops += s[i] - k
            i -= 1
    return ops


seed = 3107


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, size = 20, 200000
    cases = []
    for _ in range(count):
        nums = []
        for _ in range(size):
            high = next_random()
            low = next_random()
            nums.append(1 + (high * 32768 + low) % 1000000000)
        cases.append(nums)
    check = 0
    for r, nums in enumerate(cases):
        # k a tenth of the way up, at the middle, and nine tenths up
        for k in (100000000 + r, 500000000 + r, 900000000 + r):
            check = (check * 31 + min_operations_to_make_median_k(nums, k)) % 1000000007
    print(f"{count} arrays of {size} values, 3 targets each: checksum {check}")


main()
