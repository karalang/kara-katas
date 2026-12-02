# LeetCode #2945: Find Maximum Non-decreasing Array Length -- mirror of
# merge.kara (★): prefix sums, the candidate piece ends kept in a deque
# with rising reach `pre[j] + last[j]`, the front advanced while the next
# one still fits.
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
    print(f"{find_maximum_length([5, 2, 2])} {find_maximum_length([1, 2, 3, 4])} {find_maximum_length([4, 3, 2, 6])}")
    big = [1 + next_random() % 100000 for _ in range(100000)]
    falling = [100000 - i for i in range(100000)]
    print(f"{find_maximum_length(big)} {find_maximum_length(falling)}")
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random() % 300
        top = [3, 100, 100000][next_random() % 3]
        nums = [1 + next_random() % top for _ in range(n)]
        length = find_maximum_length(nums)
        total += length
        check = (check * 31 + length) % 1000000007
    print(f"2000 random cases: length total {total}, checksum {check}")


main()
