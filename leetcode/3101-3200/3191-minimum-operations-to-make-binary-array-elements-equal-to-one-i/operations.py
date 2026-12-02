# Mirror of operations.kara (the ★ arm) and its harness.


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
    examples = [[0, 1, 1, 1, 0, 0], [0, 1, 1, 1], [1, 1, 1], [0, 0, 0], [1, 1, 1, 1, 0]]
    print("[" + ", ".join(str(min_operations(nums)) for nums in examples) + "]")
    seed = [3191]
    random = [next_random(seed) % 2 for _ in range(100000)]
    flipped = [1] * 100000
    for _ in range(30000):
        r = next_random(seed) * 32768
        r += next_random(seed)
        at = r % 99998
        for k in range(at, at + 3):
            flipped[k] = 1 - flipped[k]
    zeros = [0] * 99999
    print(f"[{min_operations(random)}, {min_operations(flipped)}, {min_operations(zeros)}]")
    total = 0
    check = 0
    for _ in range(3000):
        n = 3 + next_random(seed) % 12
        nums = [next_random(seed) % 2 for _ in range(n)]
        operations = min_operations(nums)
        total += operations
        check = (check * 31 + operations + 1) % 1000000007
    print(f"3000 random arrays: operations sum {total}, checksum {check}")


main()
