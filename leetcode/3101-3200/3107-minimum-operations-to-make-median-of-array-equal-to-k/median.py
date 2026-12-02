# LeetCode #3107 -- the ★ arm's mirror: sorted, the median at n // 2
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
    print(f"{min_operations_to_make_median_k([2, 5, 6, 8, 5], 4)} {min_operations_to_make_median_k([2, 5, 6, 8, 5], 7)} {min_operations_to_make_median_k([1, 2, 3, 4, 5, 6], 4)}")
    wide = []
    for _ in range(100000):
        high = next_random()
        low = next_random()
        wide.append(1 + (high * 32768 + low) % 1000000000)
    low = min_operations_to_make_median_k(wide, 1)
    middle = min_operations_to_make_median_k(wide, 500000000)
    high = min_operations_to_make_median_k(wide, 1000000000)
    print(f"{low} {middle} {high}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 40
        nums = [1 + next_random() % 100 for _ in range(n)]
        k = 1 + next_random() % 100
        ops = min_operations_to_make_median_k(nums, k)
        total += ops
        check = (check * 31 + ops) % 1000000007
    print(f"20000 random arrays: operation sum {total}, checksum {check}")


main()
