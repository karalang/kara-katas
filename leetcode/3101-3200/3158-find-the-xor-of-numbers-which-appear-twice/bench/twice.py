# LeetCode #3158 -- the ★ arm in Python: a count for each value from 1 to
# 50, every value counted twice folded into the xor.


def duplicate_numbers_xor(nums):
    count = [0] * 51
    for x in nums:
        count[x] += 1
    xor = 0
    for v in range(1, 51):
        if count[v] == 2:
            xor ^= v
    return xor


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw(top, seed):
    nums = []
    for v in range(1, top + 1):
        copies = next_random(seed) % 3
        if len(nums) + copies <= 50:
            nums.extend([v] * copies)
    if not nums:
        nums.append(1 + next_random(seed) % top)
    for i in range(len(nums) - 1, 0, -1):
        j = next_random(seed) % (i + 1)
        nums[i], nums[j] = nums[j], nums[i]
    return nums


def main():
    seed = [3158]
    cases = [draw(50, seed) for _ in range(50000)]
    total = 0
    check = 0
    for _ in range(16):
        for nums in cases:
            x = duplicate_numbers_xor(nums)
            total += x
            check = (check * 31 + x) % 1000000007
    print(f"50000 arrays of up to 50 values, 16 rounds: xor sum {total}, checksum {check}")


main()
