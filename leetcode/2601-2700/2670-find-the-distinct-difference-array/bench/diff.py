# LeetCode #2670: Find the Distinct Difference Array -- the ★ arm in
# Python, benched: every count taken first, then a walk forward adding to
# the prefix at a first sight and taking from the suffix at a last; the
# same workload as diff.kara.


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


def place(n):
    a = next_random()
    b = next_random()
    return (a * 32768 + b) % n


def main():
    n = 200000
    nums = [next_random() % 50 + 1 for _ in range(n)]
    check = 0
    for pass_ in range(600):
        for _ in range(100):
            i = place(n)
            nums[i] = next_random() % 50 + 1
        diff = distinct_difference_array(nums)
        check = (check * 1009 + sum(diff) + 10000000 + pass_) % 1000000007
        for j in range(0, n, 1000):
            check = (check * 31 + diff[j] + 100) % 1000000007
    print(f"600 passes over 200000 numbers: checksum {check}")


main()
