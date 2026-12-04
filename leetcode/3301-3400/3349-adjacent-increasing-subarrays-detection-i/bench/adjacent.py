# LeetCode #3349 -- the bench, in Python, the same as adjacent.kara: run
# lengths up[i] of the strictly increasing run ending at i, and two
# adjacent subarrays of length k, the first ending at i, when up[i] and
# up[i + k] reach k.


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


def main():
    # 14000 arrays of 100 values, the constraints' most, all drawn before
    # any is answered, rising in steps 1 time in 1 to 6; each asked for
    # every k from 1 to 50
    seed = [3349]
    arrays = []
    for _ in range(14000):
        rise = 1 + next_random(seed) % 6
        nums = [next_random(seed) % 21 - 10]
        for i in range(1, 100):
            if next_random(seed) % rise == 0:
                step = -(next_random(seed) % 10)
            else:
                step = 1 + next_random(seed) % 10
            nums.append(nums[i - 1] + step)
        arrays.append(nums)
    yes = 0
    check = 0
    for nums in arrays:
        for k in range(1, 51):
            found = has_increasing_subarrays(nums, k)
            if found:
                yes += 1
            check = (check * 3 + (2 if found else 1)) % 1000000007
    print(f"{len(arrays)} arrays of 100 values, every k: {yes} true, checksum {check}")


main()
