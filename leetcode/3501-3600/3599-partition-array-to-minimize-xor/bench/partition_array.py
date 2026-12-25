#!/usr/bin/env python3
# Bench for LeetCode #3599: the star arm on
# 8 cases generated in the loop. Each case
# is an array of n = 250 (the constraint
# ceiling) partitioned into k = 75 parts,
# values uniform in 1..1000000000 from the
# LCG seeded 3599 -- state = (state *
# 1103515245 + 12345) % 2147483648, draw =
# state // 65536 -- two draws combined as
# 1 + (d1 * 32768 + d2) % 1000000000 so the
# values reach the ceiling range a single
# 15-bit draw cannot. Generation is inside
# the timed region for every
# implementation. The sink folds every
# answer as check = (check * 131 + ans + 2)
# % 1000000007 and prints "8 cases:
# checksum N".


def min_xor(nums, k):
    n = len(nums)
    if k < 1 or k > n:
        return -1
    pref = [0] * (n + 1)
    for i in range(n):
        pref[i + 1] = pref[i] ^ nums[i]
    inf = 2000000000
    prev = [inf] * (n + 1)
    prev[0] = 0
    for part in range(1, k + 1):
        cur = [inf] * (n + 1)
        for i in range(part, n + 1):
            best = inf
            pi = pref[i]
            for j in range(part - 1, i):
                cand = prev[j]
                seg = pi ^ pref[j]
                if seg > cand:
                    cand = seg
                if cand < best:
                    best = cand
            cur[i] = best
        prev = cur
    return prev[n]


def main():
    state = 3599
    check = 0
    for _ in range(8):
        nums = []
        for _ in range(250):
            state = (state * 1103515245 + 12345) \
                % 2147483648
            d1 = state // 65536
            state = (state * 1103515245 + 12345) \
                % 2147483648
            d2 = state // 65536
            nums.append(
                1 + (d1 * 32768 + d2) % 1000000000)
        ans = min_xor(nums, 75)
        check = (check * 131 + ans + 2) \
            % 1000000007
    print(f"8 cases: checksum {check}")


if __name__ == "__main__":
    main()
