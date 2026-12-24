#!/usr/bin/env python3
# LeetCode #3534 bench -- Python: the
# star arm (sort by value, farthest-
# reach binary lifting) on 10 rounds of
# n = 50000 nodes whose values are the
# even numbers 0..99998 in permuted
# order -- nums[i] = ((start + i *
# 49999) % 50000) * 2, with start drawn
# per round from the LCG (seed 3534);
# 49999 is coprime to 50000, so the
# values are a permutation. With
# max_diff = 7 one edge advances at
# most 3 sorted positions, so distant
# queries need up to ~16666 edges and
# the lifting table does real work.
# Each round then draws 50000 query
# endpoint pairs from the same LCG.
# Generation is inside the timed
# region. The checksum folds in every
# answer.


def path_existence_queries_ii(n, nums,
                              max_diff, queries):
    pairs = sorted((nums[i], i)
                   for i in range(n))
    vals = [value for value, _i in pairs]
    pos = [0] * n
    for p in range(n):
        pos[pairs[p][1]] = p
    comp = []
    reach = []
    r = 0
    for p in range(n):
        if p == 0:
            comp.append(0)
        elif vals[p] - vals[p - 1] > max_diff:
            comp.append(comp[p - 1] + 1)
        else:
            comp.append(comp[p - 1])
        if r < p:
            r = p
        while (r + 1 < n
               and vals[r + 1] - vals[p]
               <= max_diff):
            r += 1
        reach.append(r)
    levels = 1
    power = 2
    while power <= n:
        levels += 1
        power *= 2
    pow2 = [1]
    for _k in range(1, levels):
        pow2.append(pow2[-1] * 2)
    up = [reach]
    for k in range(1, levels):
        prev = up[k - 1]
        up.append([prev[prev[p]]
                   for p in range(n)])
    answers = []
    for a, b in queries:
        lo = pos[a]
        hi = pos[b]
        if lo > hi:
            lo, hi = hi, lo
        if lo == hi:
            answers.append(0)
        elif comp[lo] != comp[hi]:
            answers.append(-1)
        else:
            cur = lo
            steps = 0
            for kk in range(levels):
                k = levels - 1 - kk
                if up[k][cur] < hi:
                    cur = up[k][cur]
                    steps += pow2[k]
            answers.append(steps + 1)
    return answers


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def fold_answer(check, answer):
    return (check * 131 + answer + 2) % 1000000007


def main():
    seed = 3534
    check = 0
    for _round in range(10):
        seed, r = next_random(seed)
        start = r % 50000
        nums = [((start + i * 49999) % 50000) * 2
                for i in range(50000)]
        queries = []
        for _i in range(50000):
            seed, r = next_random(seed)
            a = r % 50000
            seed, r = next_random(seed)
            queries.append([a, r % 50000])
        answers = path_existence_queries_ii(
            50000, nums, 7, queries)
        for answer in answers:
            check = fold_answer(check, answer)
    print(f"10 rounds: checksum {check}")


if __name__ == "__main__":
    main()
