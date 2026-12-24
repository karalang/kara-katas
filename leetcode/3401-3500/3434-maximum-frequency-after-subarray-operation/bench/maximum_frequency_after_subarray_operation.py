#!/usr/bin/env python3
# LeetCode #3434 bench -- Python: the star arm (one
# sweep, cnt[v] = max(cnt[v], cnt[k]) + 1 at each
# v != k, best gain recorded as cnt[v] - cnt[k])
# on 200 arrays from the LCG, each 25000 values in
# 1..5 with k in 1..5 drawn first, so source
# values compete and copies of k are lost inside
# converting subarrays. The checksum folds in each
# answer. Generation is inside the timed region.


def max_frequency(nums, k):
    cnt = [0] * 51
    best_gain = 0
    for v in nums:
        if v == k:
            cnt[k] += 1
        else:
            cnt[v] = max(cnt[v], cnt[k]) + 1
            best_gain = max(best_gain, cnt[v] - cnt[k])
    return cnt[k] + best_gain


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3434
    check = 0
    for _q in range(200):
        seed, r = next_random(seed)
        k = 1 + r % 5
        nums = []
        for _i in range(25000):
            seed, r = next_random(seed)
            nums.append(1 + r % 5)
        got = max_frequency(nums, k)
        check = (check * 131 + got) % 1000000007
    print(f"200 queries: checksum {check}")


if __name__ == "__main__":
    main()
