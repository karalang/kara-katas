# Mirror of operations.kara (the ★ arm) and its bench.


def min_operations(nums):
    nums = list(nums)
    n = len(nums)
    operations = 0
    for i in range(n - 2):
        if nums[i] == 0:
            for k in range(i, i + 3):
                nums[k] ^= 1
            operations += 1
    return operations if nums[n - 2] == 1 and nums[n - 1] == 1 else -1


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    seed = [3191]
    arrays = []
    for t in range(8):
        nums = [1] * 100000
        for _ in range(10000 * (t + 1)):
            r = next_random(seed) * 32768
            r += next_random(seed)
            at = r % 99998
            for k in range(at, at + 3):
                nums[k] = 1 - nums[k]
        arrays.append(nums)
    total = 0
    check = 0
    for _ in range(80):
        for nums in arrays:
            operations = min_operations(nums)
            total += operations
            check = (check * 31 + operations + 1) % 1000000007
    print(f"8 arrays of 100000 bits, 80 rounds: operations sum {total}, checksum {check}")


main()
