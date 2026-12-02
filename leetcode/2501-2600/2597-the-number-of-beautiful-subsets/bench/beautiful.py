# LeetCode #2597: The Number of Beautiful Subsets -- the ★ arm in Python,
# benched: the same grouping (dicts walked in sorted order) and the same
# workload as beautiful.kara.

def beautiful_subsets(nums, k):
    groups = {}
    for x in nums:
        group = groups.setdefault(x % k, {})
        group[x] = group.get(x, 0) + 1
    product = 1
    for r in sorted(groups):
        group = groups[r]
        left, taken, last = 1, 0, -1
        for value in sorted(group):
            ways = (1 << group[value]) - 1
            if last >= 0 and value - last == k:
                left, taken = left + taken, left * ways
            else:
                left, taken = left + taken, (left + taken) * ways
            last = value
        product *= left + taken
    return product - 1


seed = 2597


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    nums = [next_random() % 30 + 1 for _ in range(18)]
    check = 0
    for pass_ in range(2000000):
        i = next_random() % 18
        nums[i] = next_random() % 30 + 1
        k = next_random() % 5 + 1
        check = (check * 31 + beautiful_subsets(nums, k) + pass_) % 1000000007
    print(f"2000000 passes over 18 numbers: checksum {check}")


main()
