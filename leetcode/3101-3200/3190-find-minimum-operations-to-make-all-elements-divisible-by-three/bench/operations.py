# Mirror of operations.kara (the ★ arm) and its bench.


def minimum_operations(nums):
    return sum(1 for v in nums if v % 3 != 0)


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    seed = [3190]
    arrays = []
    for _ in range(2000):
        arrays.append([1 + next_random(seed) % 50 for _ in range(50)])
    total = 0
    check = 0
    for _ in range(1000):
        for nums in arrays:
            operations = minimum_operations(nums)
            total += operations
            check = (check * 31 + operations) % 1000000007
    print(f"2000 arrays of 50 values, 1000 rounds: operations sum {total}, checksum {check}")


main()
