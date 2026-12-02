# LeetCode #1863: Sum of All Subset XOR Totals -- the ★ arm in Python


def subset_xor_sum(nums):
    any_bits = 0
    for x in nums:
        any_bits |= x
    return any_bits << (len(nums) - 1)


# ---- test harness ---------------------------------------------------------

seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    print(f"{subset_xor_sum([1, 3])} {subset_xor_sum([5, 1, 6])} {subset_xor_sum([3, 4, 5, 6, 7, 8])}")
    print(f"{subset_xor_sum([1])} {subset_xor_sum([20])} {subset_xor_sum([7, 7])} {subset_xor_sum([1, 2, 3])} {subset_xor_sum([1, 2, 4, 8, 16])}")
    print(f"the most: {subset_xor_sum([20] * 12)} {subset_xor_sum([1, 2, 4, 8, 16, 3, 5, 9, 17, 6, 10, 18])} {subset_xor_sum(list(range(1, 13)))}")
    seed = 1863
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 12
        nums = [1 + next_random() % 20 for _ in range(n)]
        check = (check * 31 + subset_xor_sum(nums)) % 1000000007
    print(f"3000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
