# LeetCode #2903: Find Indices With Index and Value Difference I -- the
# bench's Python mirror (see indices.kara).


def find_indices(nums, index_difference, value_difference):
    for i in range(len(nums)):
        for j in range(i + index_difference, len(nums)):
            if abs(nums[i] - nums[j]) >= value_difference:
                return [i, j]
    return [-1, -1]


def main():
    seed = 2903

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    count, rounds, n = 100000, 20, 100
    cases = []
    for _ in range(count):
        nums = [next_random() % 51 for _ in range(n)]
        d = next_random() % (n + 1)
        v = next_random() % 51
        cases.append((nums, d, v))
    found = 0
    check = 0
    for rnd in range(rounds):
        for nums, d, v in cases:
            pair = find_indices(nums, d, v)
            if pair[0] >= 0:
                found += 1
            check = (check * 31 + (pair[0] + 1) * 101 + pair[1] + 1 + rnd) % 1000000007
    print(f"{count} cases of {n}, {rounds} rounds: {found} pairs found, checksum {check}")


main()
