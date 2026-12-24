#!/usr/bin/env python3
# LeetCode #3416: Subsequences with a Unique Middle Mode II --
# Python mirror of the star arm: fix the middle index, sweep
# it left to right maintaining the value frequencies on each
# side (values compressed to codes by sorting, deduplicating
# and bisecting) plus five aggregate sums over those
# frequencies, take all left-pair/right-pair combinations,
# remove those with zero or one further copy of the middle
# value, and add back the one-copy combinations whose three
# other values are pairwise distinct -- the distinct-pair and
# triple counts read off the aggregates in O(1) per middle.

from bisect import bisect_left

MOD = 1000000007


def choose2(x):
    return x * (x - 1) // 2


def mul_mod(a, b):
    return (a % MOD) * (b % MOD) % MOD


def sub_mod(a, b):
    return (a - b + MOD) % MOD


def subsequences_with_middle_mode(nums):
    n = len(nums)
    if n < 5:
        return 0
    vals = sorted(set(nums))
    codes = [bisect_left(vals, x) for x in nums]
    d = len(vals)
    left = [0] * d
    right = [0] * d
    for i in range(2):
        left[codes[i]] += 1
    for i in range(3, n):
        right[codes[i]] += 1
    # Aggregate sums over all values: pp/ss/ps/pss/spp for
    # sum left^2, sum right^2, sum left*right,
    # sum left*right^2 and sum left^2*right.
    pp = ss = ps = pss = spp = 0
    for v in range(d):
        pp += left[v] * left[v]
        ss += right[v] * right[v]
        ps += left[v] * right[v]
        pss += left[v] * right[v] * right[v]
        spp += left[v] * left[v] * right[v]
    ans = 0
    for i in range(2, n - 2):
        a = codes[i]
        la = left[a]
        ra = right[a]
        lo = i - la
        ro = n - 1 - i - ra
        left_pairs = (lo * lo - (pp - la * la)) // 2
        right_pairs = (ro * ro - (ss - ra * ra)) // 2
        triple_left = lo * right_pairs - ro * (ps - la * ra) + (pss - la * ra * ra)
        triple_right = ro * left_pairs - lo * (ps - la * ra) + (spp - la * la * ra)
        cur = mul_mod(choose2(i), choose2(n - 1 - i))
        cur = sub_mod(cur, mul_mod(choose2(lo), choose2(ro)))
        cur = sub_mod(cur, mul_mod(mul_mod(la, lo), choose2(ro)))
        cur = sub_mod(cur, mul_mod(mul_mod(choose2(lo), ra), ro))
        cur = (cur + mul_mod(la, triple_left)) % MOD
        cur = (cur + mul_mod(ra, triple_right)) % MOD
        ans = (ans + cur) % MOD
        # codes[i] joins the left side, then codes[i + 1]
        # leaves the right side; the aggregate updates run in
        # sequence, so they compose when the codes agree.
        l, r = left[a], right[a]
        pp += 2 * l + 1
        ps += r
        pss += r * r
        spp += (2 * l + 1) * r
        left[a] += 1
        b = codes[i + 1]
        l, r = left[b], right[b]
        ss += -2 * r + 1
        ps -= l
        pss += l * (-2 * r + 1)
        spp -= l * l
        right[b] -= 1
    return ans


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_nums(seed, n, m):
    nums = []
    for _ in range(n):
        seed, r = next_random(seed)
        nums.append(r % m - 1)
    return seed, nums


def main():
    shown = [
        subsequences_with_middle_mode([1, 1, 1, 1, 1, 1]),
        subsequences_with_middle_mode([1, 2, 2, 3, 3, 4]),
        subsequences_with_middle_mode([0, 1, 2, 3, 4, 5, 6, 7, 8]),
        subsequences_with_middle_mode([1, 1, 1, 1, 1]),
        subsequences_with_middle_mode([1, 2, 3, 4, 5]),
        subsequences_with_middle_mode([2, 2, 2, 2, 2, 2, 2]),
        subsequences_with_middle_mode([1, 1, 2, 3, 4]),
        subsequences_with_middle_mode([1, 2, 1, 3, 4]),
        subsequences_with_middle_mode([1, 2, 2, 2, 3]),
        subsequences_with_middle_mode([2, 1, 2, 1, 2]),
        subsequences_with_middle_mode([1, 1, 2, 2, 3]),
        subsequences_with_middle_mode([5, 5, 5, 1, 1, 1]),
        subsequences_with_middle_mode(
            [1000000000, -1000000000, 1000000000, 0, 1]),
        subsequences_with_middle_mode([1, 1, 1, 1]),
        subsequences_with_middle_mode([1, 1]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: [1, 1, 2, 3, 2] repeated 12 times (60 values).
    big = [[1, 1, 2, 3, 2][i % 5] for i in range(60)]
    print(f"big case: {subsequences_with_middle_mode(big)}")
    # 2000 random cases: 5..16 values over 1..4 distinct
    # values drawn from -1 upward.
    seed = 3416
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 5 + r % 12
        seed, r = next_random(seed)
        m = 1 + r % 4
        seed, nums = random_nums(seed, n, m)
        check = fold_check(check, subsequences_with_middle_mode(nums))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
