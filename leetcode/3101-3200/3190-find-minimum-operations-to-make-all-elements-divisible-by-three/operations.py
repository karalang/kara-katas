# Mirror of operations.kara (the ★ arm) and its harness.


def minimum_operations(nums):
    return sum(1 for v in nums if v % 3 != 0)


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    examples = [[1, 2, 3, 4], [3, 6, 9], [50], [49], list(range(1, 51))]
    print("[" + ", ".join(str(minimum_operations(nums)) for nums in examples) + "]")
    seed = [3190]
    total = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 50
        nums = [1 + next_random(seed) % 50 for _ in range(n)]
        operations = minimum_operations(nums)
        total += operations
        check = (check * 31 + operations) % 1000000007
    print(f"3000 random arrays: operations sum {total}, checksum {check}")


main()
