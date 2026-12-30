#!/usr/bin/env python3
# Bench for LeetCode #3655: the star arm
# on 8 cases generated in the loop. Each
# case has n = q = 12000, drawn from the
# LCG seeded 3655 -- state = (state *
# 1103515245 + 12345) % 2147483648, draw
# = state / 65536 -- continuing across
# cases. First nums, 1 + draw % 1000000.
# Then each query: l uniform in
# 0..11999, r uniform in l..11999, k
# uniform in 1..64, v = 1 + draw %
# 100000, which the draw's range caps at
# 32768. Every stride is at or below the
# bound isqrt(12000) + 1 = 110, so this
# is the small-stride batching workload
# the II variant exists for: each query
# becomes two residue-chain events (one
# a modular inverse by Fermat), and the
# sweep touches every chain of every
# stride 1..64. Generation is inside the
# timed region for every implementation.
# The sink folds every answer as check =
# (check * 131 + ans) % 1000000007 and
# prints "8 cases: checksum N".

import math

MOD = 1000000007


def xor_after_queries(nums, queries):
    n = len(nums)
    a = list(nums)
    bound = math.isqrt(n) + 1
    events = [[[] for _ in range(k)]
              for k in range(bound + 1)]
    for l, r, k, v in queries:
        if k > bound:
            idx = l
            while idx <= r:
                a[idx] = a[idx] * v % MOD
                idx += k
        else:
            res = l % k
            t1 = (l - res) // k
            t2 = (r - res) // k
            events[k][res].append((t1, v))
            if t2 + 1 <= (n - 1 - res) // k:
                events[k][res].append(
                    (t2 + 1, pow(v, MOD - 2, MOD)))
    for k in range(1, bound + 1):
        for res in range(k):
            ev = events[k][res]
            if not ev:
                continue
            ev.sort()
            cur = 1
            ptr = 0
            t = 0
            idx = res
            while idx < n:
                while ptr < len(ev) and ev[ptr][0] == t:
                    cur = cur * ev[ptr][1] % MOD
                    ptr += 1
                if cur != 1:
                    a[idx] = a[idx] * cur % MOD
                idx += k
                t += 1
    ans = 0
    for x in a:
        ans ^= x
    return ans


def main():
    state = 3655
    check = 0

    def next_random():
        nonlocal state
        state = (state * 1103515245
                 + 12345) % 2147483648
        return state // 65536

    for _case in range(8):
        n = 12000
        nums = [1 + next_random() % 1000000
                for _ in range(n)]
        queries = []
        for _j in range(12000):
            l = next_random() % n
            r = l + next_random() % (n - l)
            k = 1 + next_random() % 64
            v = 1 + next_random() % 100000
            queries.append([l, r, k, v])
        ans = xor_after_queries(nums, queries)
        check = (check * 131 + ans) % MOD
    print(f"8 cases: checksum {check}")


if __name__ == "__main__":
    main()
