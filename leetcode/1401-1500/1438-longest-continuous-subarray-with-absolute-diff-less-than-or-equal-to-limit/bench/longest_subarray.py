# LeetCode #1438 bench -- Python: the ★ arm (two monotonic deques of
# indices) on 200 windows of 100000 numbers at limit 500, each window's
# place in a pool of 200000 drawn numbers from 1 to 1000 taken from the
# checksum so far.

from collections import deque


def longest_subarray(nums, limit):
    inc, dec = deque(), deque()
    left = best = 0
    for right, v in enumerate(nums):
        while inc and nums[inc[-1]] >= v:
            inc.pop()
        inc.append(right)
        while dec and nums[dec[-1]] <= v:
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


def main():
    seed = 1438
    pool = []
    for _ in range(200000):
        seed = (seed * 1103515245 + 12345) % 2147483648
        pool.append(seed % 1000 + 1)
    check = 0
    for r in range(200):
        at = (check + r * 7919) % 100001
        check = (check * 131 + longest_subarray(pool[at:at + 100000], 500)) % 1000000007
    print(f"200 windows of 100000 numbers: checksum {check}")


main()
