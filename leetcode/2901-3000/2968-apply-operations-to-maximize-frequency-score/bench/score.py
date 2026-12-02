# LeetCode #2968: Apply Operations to Maximize Frequency Score -- Python
# mirror of score.kara (★): the numbers sorted, and two pointers over
# them, the left moving in while moving the run to its median costs more
# than k, each cost read from prefix sums.


def max_frequency_score(nums, k):
    s = sorted(nums)
    prefix = [0]
    for x in s:
        prefix.append(prefix[-1] + x)

    def cost(l, r):
        m = (l + r) // 2
        return s[m] * (m - l) - (prefix[m] - prefix[l]) + (prefix[r + 1] - prefix[m + 1]) - s[m] * (r - m)

    best = 0
    left = 0
    for right in range(len(s)):
        while cost(left, right) > k:
            left += 1
        best = max(best, right - left + 1)
    return best


seed = 2968


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, rounds = 2000, 5
    cases = []
    for _ in range(count):
        nums = [1 + (next_random() * 32768 + next_random()) % 1000000 for _ in range(1000)]
        k = (next_random() * 32768 + next_random()) % 100000000
        cases.append((nums, k))
    check = 0
    for rnd in range(rounds):
        for nums, k in cases:
            check = (check * 31 + max_frequency_score(nums, k) + rnd) % 1000000007
    print(f"{count} arrays of 1000 numbers, {rounds} rounds: checksum {check}")


main()
