#!/usr/bin/env python3
# LeetCode #3416 bench -- Python: the star arm (fix the
# middle, sweep aggregate sums over compressed values) on 10
# random arrays from the LCG: 80000..100000 values over
# 0..7, so eight distinct values at the constraint scale and
# the O(n) sweep is the work. The checksum folds in each
# answer.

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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3416
    check = 0
    for _ in range(10):
        seed, r = next_random(seed)
        n = 80000 + r % 20001
        nums = []
        for _v in range(n):
            seed, r = next_random(seed)
            nums.append(r % 8)
        check = (check * 131 + subsequences_with_middle_mode(nums)) % 1000000007
    print(f"10 random cases: checksum {check}")


if __name__ == "__main__":
    main()
