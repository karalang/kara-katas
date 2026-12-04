# LeetCode #3350 -- the bench, in Python, the same as adjacent.kara: the
# run so far and the run before it, each run offering run // 2 and
# min(previous, run).


def max_increasing_subarrays(nums):
    best = 0
    previous = 0
    current = 1
    for i in range(1, len(nums)):
        if nums[i] > nums[i - 1]:
            current += 1
        else:
            previous = current
            current = 1
        best = max(best, max(current // 2, min(previous, current)))
    return best


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 48 arrays of 200000 values, the constraints' most, all drawn before
    # any is answered: each a walk that falls 1 time in 2 to 2^13
    seed = [3350]
    arrays = []
    for a in range(48):
        fall = 2 ** (1 + a % 13)
        nums = [next_random(seed) % 1000]
        for i in range(1, 200000):
            r = next_random(seed)
            step = -(r % 50) if r % fall == 0 else 1 + r % 50
            nums.append(nums[i - 1] + step)
        arrays.append(nums)
    total = 0
    check = 0
    for nums in arrays:
        k = max_increasing_subarrays(nums)
        total += k
        check = (check * 31 + k) % 1000000007
    print(f"{len(arrays)} arrays of 200000 values: sum {total}, checksum {check}")


main()
