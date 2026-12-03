# Mirror of average.kara (the ★ arm) and its bench.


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
    seed = [3194]
    arrays = [[1 + next_random(seed) % 50 for _ in range(50)] for _ in range(2000)]
    total = 0.0
    check = 0
    for _ in range(500):
        for nums in arrays:
            average = minimum_average(nums)
            total += average
            check = (check * 31 + int(2.0 * average)) % 1000000007
    print(f"2000 arrays of 50 values, 500 rounds: average sum {total}, checksum {check}")


main()
