# LeetCode #1438: Longest Continuous Subarray With Absolute Diff Less
# Than or Equal to Limit -- Python mirror of the ★ arm: a sliding window
# whose smallest and largest values are kept at the fronts of two
# monotonic deques of indices, one rising and one falling, so each index
# enters and leaves each deque once.

from collections import deque


def longest_subarray(nums, limit):
    inc, dec = deque(), deque()  # indices, values rising / falling
    left = best = 0
    for right, x in enumerate(nums):
        while inc and nums[inc[-1]] >= x:
            inc.pop()
        inc.append(right)
        while dec and nums[dec[-1]] <= x:
            dec.pop()
        dec.append(right)
        while nums[dec[0]] - nums[inc[0]] > limit:
            if dec[0] == left:
                dec.popleft()
            if inc[0] == left:
                inc.popleft()
            left += 1
        best = max(best, right - left + 1)
    return best


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def drawn(n, lo, hi):
    return [lo + next_random() % (hi - lo + 1) for _ in range(n)]


def main():
    global seed
    shown = [
        longest_subarray([8, 2, 4, 7], 4),
        longest_subarray([10, 1, 2, 4, 7, 2], 5),
        longest_subarray([4, 2, 2, 2, 4, 4, 2, 2], 0),
        longest_subarray([1], 0),
        longest_subarray([1, 1000000000], 1000000000),
        longest_subarray([5, 5, 5], 0),
    ]
    print(" ".join(str(x) for x in shown))
    seed = 1438
    big = drawn(100000, 1, 1000)
    wide = drawn(100000, 1, 30000)
    flat = [7] * 100000
    print(f"100000 numbers: {longest_subarray(big, 500)} "
          f"{longest_subarray(flat, 0)} {longest_subarray(wide, 0)}")
    check = 0
    total = 0
    for _ in range(2000):
        n = 1 + next_random() % 40
        nums = drawn(n, 1, 20)
        limit = next_random() % 11
        best = longest_subarray(nums, limit)
        total += best
        check = (check * 131 + best) % 1000000007
    print(f"2000 random cases: {total} in all, checksum {check}")


main()
