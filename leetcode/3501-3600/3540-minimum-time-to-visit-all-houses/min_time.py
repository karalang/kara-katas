#!/usr/bin/env python3
# LeetCode #3540: Minimum Time to Visit
# All Houses -- Python mirror of the star
# arm: prefix sums in both directions,
# O(1) per leg. pref_f[k] sums
# forward[0..k], so a clockwise leg is a
# difference of prefix entries, wrapping
# through the total; a counterclockwise
# leg cur -> t spends backward[cur] down
# to backward[t + 1] (indices modulo n), a
# difference of pref_b entries shifted by
# one. Each leg pays the cheaper arc.
# Output is byte-identical to the Kara
# arms.


def min_time(forward, backward, queries):
    n = len(forward)
    pref_f = [0] * (n + 1)
    pref_b = [0] * (n + 1)
    for i in range(n):
        pref_f[i + 1] = pref_f[i] + forward[i]
        pref_b[i + 1] = pref_b[i] + backward[i]
    total_f = pref_f[n]
    total_b = pref_b[n]
    cur = 0
    total = 0
    for t in queries:
        if t >= cur:
            cost_f = pref_f[t] - pref_f[cur]
        else:
            cost_f = pref_f[t] + total_f - pref_f[cur]
        if cur >= t:
            cost_b = pref_b[cur + 1] - pref_b[t + 1]
        else:
            cost_b = (pref_b[cur + 1] + total_b
                      - pref_b[t + 1])
        total += min(cost_f, cost_b)
        cur = t
    return total


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, draw = next_random(seed)
    n = 2 + draw % 9
    forward = []
    backward = []
    queries = []
    for _i in range(n):
        seed, draw = next_random(seed)
        forward.append(1 + draw % 20)
    for _i in range(n):
        seed, draw = next_random(seed)
        backward.append(1 + draw % 20)
    seed, draw = next_random(seed)
    qlen = 1 + draw % 12
    prev = 0
    for _i in range(qlen):
        seed, draw = next_random(seed)
        q = draw % n
        if q == prev:
            q = (q + 1) % n
        queries.append(q)
        prev = q
    return seed, (forward, backward, queries)


def big_case():
    forward = []
    backward = []
    queries = []
    for i in range(1000):
        forward.append(1 + (i * 37 + 11) % 100000)
        backward.append(1 + (i * 91 + 7) % 100000)
        queries.append((1 + i * 919) % 1000)
    return forward, backward, queries


def main():
    cases = [
        ([1, 4, 4], [4, 1, 2], [1, 2, 0, 2]),
        ([1, 1, 1, 1], [2, 2, 2, 2], [1, 2, 3, 0]),
        ([5, 7], [3, 11], [1]),
        ([5, 7], [3, 11], [1, 0]),
        ([10, 10, 10], [1, 1, 1], [2]),
        ([1, 1, 1], [10, 10, 10], [2, 1]),
        ([2, 2, 2, 2, 2], [3, 3, 3, 3, 3],
         [4, 3, 2, 1, 0]),
        ([100, 1, 1, 1, 1], [1, 100, 100, 100, 100],
         [1, 2, 3, 4, 0]),
        ([1, 50, 50, 50], [50, 50, 50, 50], [1]),
        ([2, 2, 2, 2], [2, 2, 2, 2], [2]),
        ([100000, 100000, 100000],
         [100000, 100000, 100000], [1, 2, 0]),
        ([1, 100, 1], [100, 1, 100], [1, 2, 1, 2]),
    ]
    print(" ".join(str(min_time(f, b, q))
                   for f, b, q in cases))
    big_check = min_time(*big_case()) % 1000000007
    print(f"big case: checksum {big_check}")
    seed = 3540
    check = 0
    for _case in range(1000):
        seed, case = random_case(seed)
        check = (check * 131
                 + min_time(*case)) % 1000000007
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
