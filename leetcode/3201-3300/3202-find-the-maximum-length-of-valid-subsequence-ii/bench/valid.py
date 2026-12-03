# Mirror of valid.kara (the ★ arm) and its bench.


def maximum_length(nums, k):
    best = [[0] * k for _ in range(k)]
    longest = 0
    for v in nums:
        x = v % k
        for y in range(k):
            best[y][x] = best[x][y] + 1
            longest = max(longest, best[y][x])
    return longest


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    seed = [3202]
    arrays = []
    for _ in range(4):
        arrays.append([1 + (next_random(seed) * 32768 + next_random(seed)) % 10000000 for _ in range(1000)])
    total = 0
    check = 0
    for _ in range(12):
        for nums in arrays:
            length = maximum_length(nums, 1000)
            total += length
            check = (check * 31 + length) % 1000000007
    print(f"4 arrays of 1000 values with k of 1000, 12 rounds: length sum {total}, checksum {check}")


main()
