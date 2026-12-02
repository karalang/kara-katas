# LeetCode #3117 bench -- the ★ arm's mirror: a memoized search over (place,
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
    count, n, m = 48, 3000, 10
    # planted splits, a quarter disturbed at one place
    cases = [planted(n, m) for _ in range(count)]
    check = 0
    for nums, targets in cases:
        check = (check * 31 + minimum_value_sum(nums, targets) + 1) % 1000000007
    print(f"{count} arrays of {n} values in {m} pieces: checksum {check}")


main()
