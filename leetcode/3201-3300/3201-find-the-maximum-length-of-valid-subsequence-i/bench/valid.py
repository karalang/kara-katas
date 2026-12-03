# Mirror of valid.kara (the ★ arm) and its bench.


def maximum_length(nums):
    evens = sum(1 for v in nums if v % 2 == 0)
    odds = len(nums) - evens
    alternating = 1
    for i in range(1, len(nums)):
        if nums[i] % 2 != nums[i - 1] % 2:
            alternating += 1
    return max(evens, odds, alternating)


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    seed = [3201]
    arrays = []
    for _ in range(20):
        arrays.append([1 + (next_random(seed) * 32768 + next_random(seed)) % 10000000 for _ in range(200000)])
    total = 0
    check = 0
    for _ in range(5):
        for nums in arrays:
            length = maximum_length(nums)
            total += length
            check = (check * 31 + length) % 1000000007
    print(f"20 arrays of 200000 values, 5 rounds: length sum {total}, checksum {check}")


main()
