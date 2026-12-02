# LeetCode #2915: Length of the Longest Subsequence That Sums to Target
# -- the bench's Python mirror (see longest.kara).


def length_of_longest_subsequence(nums, target):
    best = [-1] * (target + 1)
    best[0] = 0
    for x in nums:
        for s in range(target, x - 1, -1):
            if best[s - x] >= 0:
                best[s] = max(best[s], best[s - x] + 1)
    return best[target]


def main():
    seed = 2915

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    count, rounds, n = 40, 5, 1000
    cases = []
    for _ in range(count):
        top = 1 + next_random() % 200
        nums = [1 + next_random() % top for _ in range(n)]
        target = 500 + next_random() % 501
        cases.append((nums, target))
    total = 0
    check = 0
    for rnd in range(rounds):
        for nums, target in cases:
            longest = length_of_longest_subsequence(nums, target)
            total += longest
            check = (check * 31 + longest + 1 + rnd) % 1000000007
    print(f"{count} cases of {n} numbers, {rounds} rounds: lengths total {total}, checksum {check}")


main()
