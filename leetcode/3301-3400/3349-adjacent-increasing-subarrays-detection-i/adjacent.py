# LeetCode #3349 -- the ★ arm in Python: run lengths up[i] of the
# strictly increasing run ending at i, and two adjacent subarrays of
# length k, the first ending at i, when up[i] and up[i + k] reach k.


def has_increasing_subarrays(nums, k):
    n = len(nums)
    up = [1] * n
    for i in range(1, n):
        if nums[i] > nums[i - 1]:
            up[i] = up[i - 1] + 1
    for i in range(k - 1, n - k):
        if up[i] >= k and up[i + k] >= k:
            return True
    return False


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def show(values):
    return "[" + ", ".join("true" if v else "false" for v in values) + "]"


def main():
    examples = [
        ([2, 5, 7, 8, 9, 2, 3, 4, 3, 1], 3),
        ([1, 2, 3, 4, 4, 4, 4, 5, 6, 7], 5),
        ([5, 5], 1),
        ([1, 2, 3, 4, 5, 6], 3),
        ([1, 2, 3, 4, 5], 3),
        ([1, 2, 3, 3, 4, 5], 3),
    ]
    print(show([has_increasing_subarrays(nums, k) for nums, k in examples]))
    seed = [3349]
    rising = [i - 1000 for i in range(100)]
    stepped = []
    while len(stepped) < 100:
        run = 1 + next_random(seed) % 12
        base = next_random(seed) % 50
        for j in range(run):
            if len(stepped) < 100:
                stepped.append(base + j)
    for nums in (rising, stepped):
        print("".join("1" if has_increasing_subarrays(nums, k) else "0" for k in range(1, 51)))
    yes = 0
    check = 0
    for _ in range(2000):
        n = 2 + next_random(seed) % 99
        rise = 1 + next_random(seed) % 6
        nums = [next_random(seed) % 2001 - 1000]
        for i in range(1, n):
            if next_random(seed) % rise == 0:
                step = -(next_random(seed) % 50)
            else:
                step = 1 + next_random(seed) % 50
            nums.append(nums[i - 1] + step)
        for k in range(1, n // 2 + 1):
            found = has_increasing_subarrays(nums, k)
            if found:
                yes += 1
            check = (check * 3 + (2 if found else 1)) % 1000000007
    print(f"2000 random arrays: {yes} true, checksum {check}")


main()
