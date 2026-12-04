# LeetCode #1425, Python mirror of constrained_subset_sum.kara: best[i],
# the most a subsequence ending at i sums to, is nums[i] plus the most of
# the k bests before it when that is positive, the places of those bests
# kept in a deque in falling order.
from collections import deque


def constrained_subset_sum(nums, k):
    best = [0] * len(nums)
    window = deque()
    answer = None
    for i in range(len(nums)):
        if window and window[0] == i - k - 1:
            window.popleft()
        before = max(best[window[0]], 0) if window else 0
        best[i] = nums[i] + before
        answer = best[i] if answer is None else max(answer, best[i])
        while window and best[window[-1]] <= best[i]:
            window.pop()
        window.append(i)
    return answer


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def drawn(n, top):
    return [next_random() % (2 * top + 1) - top for _ in range(n)]


def main():
    global seed
    firsts = [
        constrained_subset_sum([10, 2, -10, 5, 20], 2),
        constrained_subset_sum([-1, -2, -3], 1),
        constrained_subset_sum([10, -2, -10, -5, 20], 2),
        constrained_subset_sum([-5], 1),
        constrained_subset_sum([3, -1, -1, -1, 3], 3),
        constrained_subset_sum([3, -1, -1, -1, 3], 4),
        constrained_subset_sum([-3, -1, -2], 3),
    ]
    print(" ".join(str(x) for x in firsts))
    seed = 1425
    up = [10000] * 100000
    down = [-10000] * 100000
    mixed = drawn(100000, 10000)
    print(f"10^5 numbers: {constrained_subset_sum(up, 1)} {constrained_subset_sum(down, 100000)} {constrained_subset_sum(mixed, 1)} {constrained_subset_sum(mixed, 100)} {constrained_subset_sum(mixed, 100000)}")
    check = 0
    total = 0
    for _ in range(2000):
        n = 1 + next_random() % 60
        top = [10, 100, 10000][next_random() % 3]
        k = 1 + next_random() % n
        got = constrained_subset_sum(drawn(n, top), k)
        total += got
        check = ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007
    print(f"2000 random cases: {total} in all, checksum {check}")


main()
