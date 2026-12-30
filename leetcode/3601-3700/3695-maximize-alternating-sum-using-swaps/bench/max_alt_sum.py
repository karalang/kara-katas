#!/usr/bin/env python3
# Bench for LeetCode #3695: the star arm on
# 200 cases generated in the loop. The LCG
# seeded 3695 -- state = (state * 1103515245 +
# 12345) % 2147483648, draw = state // 65536 --
# continues across cases, and each case has
# n = 2000 values in 1..1000000000, each from
# two draws as 1 + (hi * 32768 + lo) %
# 1000000000, then 2000 swap pairs with
# endpoints uniform in 0..1999, so the swap
# graph has one giant component plus
# singletons and small components. Each case
# union-finds the components, sorts the
# (root, value) pairs, and scans the segments
# adding each component's largest
# even-position-count values and subtracting
# the rest; generation is inside the timed
# region for every implementation. The sink
# folds each answer as fold(check, answer),
# where fold(check, v) = (check * 131 +
# ((v % 1000000007) + 1000000007) %
# 1000000007) % 1000000007 -- the inner
# normalization keeps negative answers
# folding identically in every mirror -- and
# prints "200 cases: checksum N".


def max_alt_sum(nums, swaps):
    n = len(nums)
    if n == 0:
        return 0
    parent = list(range(n))
    size = [1] * n

    def find_root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for u, v in swaps:
        if 0 <= u < n and 0 <= v < n:
            ru = find_root(u)
            rv = find_root(v)
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
    even_cnt = [0] * n
    pairs = []
    for i in range(n):
        r = find_root(i)
        if i % 2 == 0:
            even_cnt[r] += 1
        pairs.append((r, nums[i]))
    pairs.sort()
    ans = 0
    i = 0
    while i < n:
        j = i
        while j < n and pairs[j][0] == pairs[i][0]:
            j += 1
        threshold = j - even_cnt[pairs[i][0]]
        for k in range(i, j):
            if k >= threshold:
                ans += pairs[k][1]
            else:
                ans -= pairs[k][1]
        i = j
    return ans


def main():
    state = 3695
    check = 0
    for _case in range(200):
        nums = []
        for _i in range(2000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            hi = state // 65536
            state = (state * 1103515245
                     + 12345) % 2147483648
            lo = state // 65536
            nums.append(1 + (hi * 32768 + lo)
                        % 1000000000)
        swaps = []
        for _i in range(2000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            u = (state // 65536) % 2000
            state = (state * 1103515245
                     + 12345) % 2147483648
            v = (state // 65536) % 2000
            swaps.append((u, v))
        ans = max_alt_sum(nums, swaps)
        check = (check * 131
                 + ((ans % 1000000007)
                    + 1000000007)
                 % 1000000007) % 1000000007
    print(f"200 cases: checksum {check}")


if __name__ == "__main__":
    main()
