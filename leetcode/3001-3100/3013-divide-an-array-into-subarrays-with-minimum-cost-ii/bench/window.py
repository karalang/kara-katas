# LeetCode #3013: Divide an Array Into Subarrays With Minimum Cost II --
# the bench twin of window.kara: every place after the first ranked by
# (value, place), two Fenwick trees over the ranks counting and summing
# the sliding window, and its k - 1 smallest read by descending a power of
# two at a time.


def minimum_cost(nums, k, dist):
    n = len(nums)
    need = k - 1
    order = sorted(range(1, n), key=lambda i: (nums[i], i))
    m = n - 1
    rank = [0] * n
    for r, i in enumerate(order):
        rank[i] = r + 1
    count = [0] * (m + 1)
    total = [0] * (m + 1)
    top = 1
    while top * 2 <= m:
        top *= 2
    best = None
    for r in range(1, n):
        p = rank[r]
        while p <= m:
            count[p] += 1
            total[p] += nums[r]
            p += p & -p
        gone = r - dist - 1
        if gone >= 1:
            p = rank[gone]
            while p <= m:
                count[p] -= 1
                total[p] -= nums[gone]
                p += p & -p
        if r >= need:
            at, left, acc = 0, need, 0
            step = top
            while step > 0:
                if at + step <= m and count[at + step] <= left:
                    at += step
                    left -= count[at]
                    acc += total[at]
                step //= 2
            best = acc if best is None else min(best, acc)
    return nums[0] + best


seed = 3013


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, n, rounds = 10, 100000, 2
    cases = []
    for _ in range(count):
        nums = [1 + (next_random() * 65536 + next_random()) % 1000000000 for _ in range(n)]
        k = 3 + (next_random() * 65536 + next_random()) % (n - 2)
        dist = k - 2 + (next_random() * 65536 + next_random()) % (n - k + 1)
        cases.append((nums, k, dist))
    check = 0
    for rnd in range(rounds):
        for nums, k, dist in cases:
            check = (check * 31 + minimum_cost(nums, k, dist) % 1000000007 + rnd) % 1000000007
    print(f"{count} arrays of {n} values, {rounds} rounds: checksum {check}")


main()
