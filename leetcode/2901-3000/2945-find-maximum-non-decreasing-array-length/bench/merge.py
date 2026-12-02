# LeetCode #2945: Find Maximum Non-decreasing Array Length -- bench
# mirror of merge.kara (★): prefix sums, the candidate piece ends kept in
# a deque with rising reach, the front advanced while the next one fits.
from collections import deque


def find_maximum_length(nums):
    n = len(nums)
    pre = [0] * (n + 1)
    for i in range(n):
        pre[i + 1] = pre[i] + nums[i]
    count = [0] * (n + 1)
    reach = [0] * (n + 1)
    candidates = deque([0])
    for i in range(1, n + 1):
        while len(candidates) > 1 and reach[candidates[1]] <= pre[i]:
            candidates.popleft()
        j = candidates[0]
        count[i] = count[j] + 1
        reach[i] = 2 * pre[i] - pre[j]
        while candidates and reach[candidates[-1]] >= reach[i]:
            candidates.pop()
        candidates.append(i)
    return count[n]


seed = 2945


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count = 50
    rounds = 4
    cases = [[1 + next_random() % 100000 for _ in range(100000)] for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            check = (check * 31 + find_maximum_length(nums) + rnd) % 1000000007
    print(f"{count} arrays of 100000 numbers, {rounds} rounds: checksum {check}")


main()
