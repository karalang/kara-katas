# LeetCode #3158 -- mirror of the ★ arm (a_twice.kara): a count for each
# value from 1 to 50, every value counted twice folded into the xor.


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
    every = list(range(1, 26)) + list(range(25, 0, -1))
    once = list(range(1, 51))
    answers = [
        duplicate_numbers_xor([1, 2, 1, 3]),
        duplicate_numbers_xor([1, 2, 3]),
        duplicate_numbers_xor([1, 2, 2, 1]),
        duplicate_numbers_xor(every),
        duplicate_numbers_xor([50]),
        duplicate_numbers_xor(once),
    ]
    print("[" + ", ".join(str(a) for a in answers) + "]")
    seed = [3158]
    total = 0
    check = 0
    for t in range(20000):
        top = [1, 5, 20, 50][t % 4]
        x = duplicate_numbers_xor(draw(top, seed))
        total += x
        check = (check * 31 + x) % 1000000007
    print(f"20000 random arrays: xor sum {total}, checksum {check}")


main()
