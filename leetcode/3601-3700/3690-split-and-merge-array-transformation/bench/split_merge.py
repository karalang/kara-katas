#!/usr/bin/env python3
# Bench for LeetCode #3690: the star arm on
# 1000 cases generated in the loop. The LCG
# seeded 3690 -- state = (state * 1103515245
# + 12345) % 2147483648, each draw state //
# 65536 after one step -- continues across
# cases, and each case is two independent
# Fisher-Yates shuffles of [0, 1, 2, 3, 4, 5]
# (the n = 6 ceiling; the values are just
# labels), j uniform in 0..i for i from 5
# down to 1. Each case runs the star BFS --
# deque queue, set of tuples visited,
# leftward moves only -- and the answer x
# folds into the sink as check = (check *
# 131 + x) % 1000000007. Generation is
# inside the timed region for every
# implementation. Prints "1000 cases:
# checksum N".
#

from collections import deque


def split_merge(nums1, nums2):
    start = tuple(nums1)
    target = tuple(nums2)
    if start == target:
        return 0
    visited = {start}
    queue = deque([(start, 0)])
    while queue:
        cur, d = queue.popleft()
        for l in range(6):
            for r in range(l, 6):
                for p in range(l):
                    nxt = (cur[:p] + cur[l:r + 1]
                           + cur[p:l]
                           + cur[r + 1:])
                    if nxt == target:
                        return d + 1
                    if nxt not in visited:
                        visited.add(nxt)
                        queue.append((nxt, d + 1))
    return -1


def main():
    seed = 3690
    check = 0

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) \
            % 2147483648
        return seed // 65536

    def shuffled():
        out = [0, 1, 2, 3, 4, 5]
        for i in range(5, 0, -1):
            j = next_random() % (i + 1)
            out[i], out[j] = out[j], out[i]
        return out

    for _case in range(1000):
        a = shuffled()
        b = shuffled()
        ans = split_merge(a, b)
        check = (check * 131 + ans) % 1000000007
    print(f"1000 cases: checksum {check}")


if __name__ == "__main__":
    main()
