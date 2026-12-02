# LeetCode #2670: Find the Distinct Difference Array -- the ★ arm in
# Python: every number's count taken first, then a walk forward adding to
# the prefix's distinct count at a first sight and taking from the
# suffix's when a count left behind reaches 0. Prints the same lines as
# diff.kara.


def distinct_difference_array(nums):
    left = [0] * 51
    for x in nums:
        left[x] += 1
    suffix = sum(1 for c in left if c > 0)
    seen = [False] * 51
    prefix = 0
    diff = []
    for x in nums:
        if not seen[x]:
            seen[x] = True
            prefix += 1
        left[x] -= 1
        if left[x] == 0:
            suffix -= 1
        diff.append(prefix - suffix)
    return diff


seed = 2670


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [[1, 2, 3, 4, 5], [3, 2, 3, 4, 2], [7], [5, 5, 5], [1, 2, 1, 2, 1, 2], [50, 1, 49, 2]]
    for nums in fixed:
        print(f"{show(nums)} -> {show(distinct_difference_array(nums))}")
    for count, most, top in [(2000, 10, 6), (3, 50, 50)]:
        total = check = 0
        for _ in range(count):
            n = most if count == 3 else next_random() % most + 1
            nums = [next_random() % top + 1 for _ in range(n)]
            for d in distinct_difference_array(nums):
                total += d
                check = (check * 1009 + d + 100) % 1000000007
        print(f"{count} arrays of up to {most} numbers: total {total}, checksum {check}")


main()
