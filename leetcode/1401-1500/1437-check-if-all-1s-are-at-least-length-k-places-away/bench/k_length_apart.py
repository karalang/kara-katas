# LeetCode #1437 bench -- Python: the star arm, same workload.
def k_length_apart(nums, k):
    last = -1
    for i, x in enumerate(nums):
        if x == 1:
            if last >= 0 and i - last - 1 < k:
                return False
            last = i
    return True

seed = 1437
check = 0
for _ in range(200):
    nums = []
    for _ in range(100000):
        seed = (seed * 1103515245 + 12345) % 2147483648
        nums.append(1 if len(nums) % 100 == 0 else 0)
    check = (check * 131 + (1 if k_length_apart(nums, 99) else 0)) % 1000000007
print(f"200 rounds of 100000 numbers: checksum {check}")
