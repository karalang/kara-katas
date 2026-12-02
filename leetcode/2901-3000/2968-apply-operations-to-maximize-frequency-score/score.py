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
    print(f"{max_frequency_score([1, 2, 6, 4], 3)} {max_frequency_score([1, 4, 4, 2, 4], 0)}")
    big = [1 + (next_random() * 32768 + next_random()) % 1000000000 for _ in range(100000)]
    print(f"{max_frequency_score(big, 100000000000000)} {max_frequency_score(big, 1000000000)}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 60
        top = [10, 1000, 1000000000][next_random() % 3]
        nums = [1 + (next_random() * 32768 + next_random()) % top for _ in range(n)]
        k = (next_random() * 32768 + next_random()) * 8 % [11, 1001, 10000000001][next_random() % 3]
        found = max_frequency_score(nums, k)
        total += found
        check = (check * 31 + found) % 1000000007
    print(f"20000 random cases: {total} in all, checksum {check}")


main()
