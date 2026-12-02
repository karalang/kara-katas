# LeetCode #1863: Sum of All Subset XOR Totals -- the bench in Python: the
# same ★ algorithm and workload as subset_xor_sum.kara.


def subset_xor_sum(nums):
    any_bits = 0
    for x in nums:
        any_bits |= x
    return any_bits << (len(nums) - 1)


seed = 1863


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    lists = []
    for _ in range(1000):
        n = 1 + next_random() % 12
        lists.append([1 + next_random() % 20 for _ in range(n)])
    check = 0
    for call in range(20000000):
        check = (check * 31 + subset_xor_sum(lists[(check * 7 + call) % 1000])) % 1000000007
    print(f"20000000 calls: checksum {check}")


main()
