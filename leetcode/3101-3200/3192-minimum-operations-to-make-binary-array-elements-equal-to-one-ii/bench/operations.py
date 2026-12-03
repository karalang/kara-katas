# Mirror of operations.kara (the ★ arm) and its bench. Each answer is
# given its own copy of the array, as the Kāra arm takes it `own`.


def min_operations(nums):
    operations = 0
    for v in nums:
        if v ^ (operations % 2) == 0:
            operations += 1
    return operations


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    seed = [3192]
    arrays = []
    for t in range(8):
        # a 1 in 2 .. 9 chance that a bit differs from the one before
        nums = []
        bit = next_random(seed) % 2
        for _ in range(100000):
            if next_random(seed) % (t + 2) == 0:
                bit = 1 - bit
            nums.append(bit)
        arrays.append(nums)
    total = 0
    check = 0
    for _ in range(130):
        for nums in arrays:
            operations = min_operations(list(nums))
            total += operations
            check = (check * 31 + operations) % 1000000007
    print(f"8 arrays of 100000 bits, 130 rounds: operations sum {total}, checksum {check}")


main()
