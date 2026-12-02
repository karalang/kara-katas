# LeetCode #2680: Maximum OR -- benchmark. The ★ arm's answer: the ORs
# of the numbers after each place, then every place tried as the one
# doubled k times with the OR of those before it. The same workload as
# maximum_or.kara.


def maximum_or(nums, k):
    n = len(nums)
    after = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        after[i] = after[i + 1] | nums[i]
    before = 0
    best = 0
    for i in range(n):
        best = max(best, before | (nums[i] << k) | after[i + 1])
        before |= nums[i]
    return best


seed = 2680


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
    nums = [place(1048576) + 1 for _ in range(n)]
    check = 0
    for p in range(500):
        for _ in range(1000):
            i = place(n)
            nums[i] = place(1048576) + 1
        k = p % 15 + 1
        check = (check * 1009 + maximum_or(nums, k) % 1000000007 + p) % 1000000007
    print(f"500 passes over 200000 numbers: checksum {check}")


main()
