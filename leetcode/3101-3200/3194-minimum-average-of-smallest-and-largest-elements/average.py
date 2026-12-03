# Mirror of average.kara (the ★ arm) and its harness.


def minimum_average(nums):
    ordered = sorted(nums)
    n = len(ordered)
    least = float("inf")
    for i in range(n // 2):
        average = (ordered[i] + ordered[n - 1 - i]) / 2.0
        least = min(least, average)
    return least


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    examples = [[7, 8, 3, 4, 15, 13, 4, 1], [1, 9, 8, 3, 10, 5], [1, 2, 3, 7, 8, 9], [50, 50], [1, 50]]
    print(str([minimum_average(nums) for nums in examples]))
    seed = [3194]
    total = 0.0
    check = 0
    for _ in range(3000):
        n = 2 * (1 + next_random(seed) % 25)
        nums = [1 + next_random(seed) % 50 for _ in range(n)]
        average = minimum_average(nums)
        total += average
        check = (check * 31 + int(2.0 * average)) % 1000000007
    print(f"3000 random arrays: average sum {total}, checksum {check}")


main()
