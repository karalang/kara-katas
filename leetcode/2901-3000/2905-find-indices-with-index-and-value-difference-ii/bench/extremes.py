# LeetCode #2905: Find Indices With Index and Value Difference II -- the
# bench's Python mirror (see extremes.kara).


def find_indices(nums, index_difference, value_difference):
    low = high = 0
    for j in range(index_difference, len(nums)):
        i = j - index_difference
        if nums[i] < nums[low]:
            low = i
        if nums[i] > nums[high]:
            high = i
        if nums[j] - nums[low] >= value_difference:
            return [low, j]
        if nums[high] - nums[j] >= value_difference:
            return [high, j]
    return [-1, -1]


def main():
    seed = 2905

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    count, rounds, n = 200, 5, 100000
    cases = []
    for _ in range(count):
        nums = [(next_random() * 32768 + next_random()) % 1000000000 for _ in range(n)]
        d = next_random() % n
        v = 999980000 + next_random() % 20001
        cases.append((nums, d, v))
    found = 0
    check = 0
    for rnd in range(rounds):
        for nums, d, v in cases:
            pair = find_indices(nums, d, v)
            if pair[0] >= 0:
                found += 1
            check = (check * 31 + (pair[0] + 1) * 100003 + pair[1] + 1 + rnd) % 1000000007
    print(f"{count} cases of {n}, {rounds} rounds: {found} pairs found, checksum {check}")


main()
