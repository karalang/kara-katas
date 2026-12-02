# LeetCode #3117 -- the ★ arm's mirror: a memoized search over (place,
# piece, AND so far), the piece either going on or ending where its AND
# meets the target.

import sys

sys.setrecursionlimit(20000)


def minimum_value_sum(nums, targets):
    n = len(nums)
    m = len(targets)
    memo = {}

    def best(i, j, so_far):
        if j == m:
            return 0 if i == n else -1
        if i == n:
            return -1
        key = (i, j, so_far)
        if key in memo:
            return memo[key]
        here = so_far & nums[i]
        answer = -1
        if here & targets[j] == targets[j]:
            go_on = best(i + 1, j, here)
            if go_on != -1:
                answer = go_on
            if here == targets[j]:
                end = best(i + 1, j + 1, -1)
                if end != -1 and (answer == -1 or end + nums[i] < answer):
                    answer = end + nums[i]
        memo[key] = answer
        return answer

    return best(0, 0, -1)


seed = 3117


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def planted(n, m):
    nums = []
    for _ in range(n):
        low = next_random() % 64
        nums.append(1 + low + 64 * (next_random() % 4))
    cuts = [0]
    while len(cuts) < m:
        c = 1 + next_random() % (n - 1)
        if c not in cuts:
            cuts.append(c)
    cuts.sort()
    cuts.append(n)
    targets = []
    for p in range(m):
        a = -1
        for x in nums[cuts[p]:cuts[p + 1]]:
            a &= x
        targets.append(a)
    if next_random() % 4 == 0:
        at = next_random() % n
        nums[at] = next_random() % 256
    return nums, targets


def main():
    first = minimum_value_sum([1, 4, 3, 3, 2], [0, 3, 3, 2])
    second = minimum_value_sum([2, 3, 5, 7, 7, 7, 5], [0, 7, 5])
    third = minimum_value_sum([1, 2, 3, 4], [2])
    print(f"{first} {second} {third}")
    wide, wide_targets = planted(3000, 10)
    print(f"{minimum_value_sum(wide, wide_targets)}")
    total = 0
    check = 0
    for _ in range(4000):
        n = 2 + next_random() % 39
        m = 1 + next_random() % min(n, 6)
        nums, targets = planted(n, m)
        s = minimum_value_sum(nums, targets)
        total += s
        check = (check * 31 + s + 1) % 1000000007
    print(f"4000 planted splits: value sum {total}, checksum {check}")


main()
