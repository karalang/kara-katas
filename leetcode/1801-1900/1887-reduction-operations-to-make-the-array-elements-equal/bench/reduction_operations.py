# LeetCode #1887: Reduction Operations to Make the Array Elements Equal -- the
# bench in Python: the same ★ algorithm and workload as
# reduction_operations.kara.


def reduction_operations(nums):
    s = sorted(nums)
    below = 0
    ops = 0
    for i in range(1, len(s)):
        if s[i] != s[i - 1]:
            below += 1
        ops += below
    return ops


seed = 1887


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    cases = []
    for _ in range(20):
        cases.append([1 + next_random() % 50000 for _ in range(50000)])
    check = 0
    for call in range(300):
        nums = cases[(check * 7 + call) % 20]
        check = (check * 31 + reduction_operations(nums)) % 1000000007
    print(f"300 calls: checksum {check}")


main()
