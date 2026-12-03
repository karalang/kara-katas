# Mirror of operations.kara (the ★ arm) and its harness.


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
    examples = [[0, 1, 1, 0, 1], [1, 0, 0, 0], [1], [0], [1, 1, 0, 1]]
    print("[" + ", ".join(str(min_operations(nums)) for nums in examples) + "]")
    seed = [3192]
    random = [next_random(seed) % 2 for _ in range(100000)]
    zeros = [0] * 100000
    alternating = [i % 2 for i in range(100000)]
    print(f"[{min_operations(random)}, {min_operations(zeros)}, {min_operations(alternating)}]")
    total = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 14
        nums = [next_random(seed) % 2 for _ in range(n)]
        operations = min_operations(nums)
        total += operations
        check = (check * 31 + operations) % 1000000007
    print(f"3000 random arrays: operations sum {total}, checksum {check}")


main()
