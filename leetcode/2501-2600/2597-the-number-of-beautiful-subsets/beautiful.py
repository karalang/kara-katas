# LeetCode #2597: The Number of Beautiful Subsets -- a Python mirror of
# the ★ arm (beautiful.kara): the numbers grouped by remainder mod k, each
# group walked in order of value with the house-robber recurrence, and
# the groups' counts multiplied, less the empty subset. Prints the same
# output as every arm.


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


# ---- test harness ---------------------------------------------------------

seed = 2597


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(nums):
    return "[" + ", ".join(str(x) for x in nums) + "]"


def main():
    fixed = [([2, 4, 6], 2), ([1], 1), (list(range(1, 19)), 1), ([5] * 18, 1),
             ([1, 500, 1000, 1000], 1000), ([1, 1000, 1, 1000], 999)]
    for nums, k in fixed:
        print(f"{show(nums)}, k {k} -> {beautiful_subsets(nums, k)}")
    for count, most, top, widest in [(300, 10, 10, 4), (3, 18, 30, 5)]:
        total = 0
        check = 0
        for _ in range(count):
            n = 18 if most == 18 else next_random() % most + 1
            nums = [next_random() % top + 1 for _ in range(n)]
            k = next_random() % widest + 1
            answer = beautiful_subsets(nums, k)
            total += answer
            check = (check * 31 + answer) % 1000000007
        print(f"{count} arrays of up to {most} numbers to {top}, k up to {widest}: total {total}, checksum {check}")


main()
