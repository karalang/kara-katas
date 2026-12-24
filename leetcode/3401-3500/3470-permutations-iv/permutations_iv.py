#!/usr/bin/env python3
# LeetCode #3470: Permutations IV --
# Python mirror of the star arm: lexicographic
# construction with a capped factorial table. At each
# position candidates are tried in increasing order;
# fixing a candidate forces every later parity, so its
# completions are zero when the remaining odd/even
# counts cannot fill the forced pattern, else
# (remaining odds)! * (remaining evens)!. Whole blocks
# are skipped by subtracting them from the rank.
# Counts are capped at 10^15 + 1, one past the largest
# k, with a divide-before-multiply cap test -- the
# same cap the Kara arm needs to keep 2 * 50! * 50!
# inside i64, mirrored here so the two agree step for
# step even though Python ints would not overflow.

CAP = 1000000000000001


def permute(n, k):
    if n < 1 or k < 1:
        return []
    fact = [1]
    for i in range(1, 51):
        prev = fact[i - 1]
        fact.append(CAP if prev > CAP // i else prev * i)
    used = [False] * (n + 1)
    odds = (n + 1) // 2
    evens = n // 2
    rank = k
    # The parity the previous pick forbids; 2 forbids
    # nothing, which is the first position.
    prev_parity = 2
    out = []
    for _pos in range(n):
        picked = 0
        for v in range(1, n + 1):
            if used[v] or v % 2 == prev_parity:
                continue
            rest_odds = odds - v % 2
            rest_evens = evens - (1 - v % 2)
            rest = rest_odds + rest_evens
            if rest == 0:
                block = 1
            else:
                # The next position needs the parity
                # opposite v, filling ceil(rest / 2) of
                # the remaining slots.
                need = (rest + 1) // 2
                if v % 2 == 1:
                    feasible = rest_evens == need and rest_odds == rest - need
                else:
                    feasible = rest_odds == need and rest_evens == rest - need
                if not feasible:
                    block = 0
                elif fact[rest_odds] > CAP // fact[rest_evens]:
                    block = CAP
                else:
                    block = fact[rest_odds] * fact[rest_evens]
            if rank > block:
                rank -= block
            else:
                picked = v
                break
        if picked == 0:
            return []
        used[picked] = True
        odds -= picked % 2
        evens -= 1 - picked % 2
        prev_parity = picked % 2
        out.append(picked)
    return out


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def show(nums):
    if not nums:
        return "[]"
    return " ".join(str(x) for x in nums)


# A random case within the constraints: n in 1..100,
# and k drawn at one of four scales (up to 20, 10^6,
# 10^12 or 10^15) so small n often has a valid answer
# and large n exercises the capped counts. The four
# draws a..d (each below 32768) combine into a raw
# value below 2^60, inside i64.
def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 100
    seed, r = next_random(seed)
    mode = r % 4
    seed, a = next_random(seed)
    seed, b = next_random(seed)
    seed, c = next_random(seed)
    seed, d = next_random(seed)
    raw = ((a * 32768 + b) * 32768 + c) * 32768 + d
    if mode == 0:
        limit = 20
    elif mode == 1:
        limit = 1000000
    elif mode == 2:
        limit = 1000000000000
    else:
        limit = 1000000000000000
    return seed, n, 1 + raw % limit


def main():
    shown = [
        permute(4, 6),
        permute(3, 2),
        permute(2, 3),
        permute(1, 1),
        permute(1, 2),
        permute(2, 1),
        permute(2, 2),
        permute(3, 1),
        permute(3, 3),
        permute(4, 1),
        permute(4, 8),
        permute(4, 9),
        permute(5, 6),
        permute(5, 12),
        permute(6, 36),
        permute(6, 72),
        permute(10, 28800),
        permute(10, 28801),
        permute(21, 1000000000000000),
    ]
    print(" | ".join(show(result) for result in shown))
    # the big case: n = 100 (the constraint maximum)
    # at k = 10^15 (the k maximum). The total number of
    # alternating permutations is 2 * 50! * 50!, far
    # beyond i64, so every count on the way is capped.
    print(f"big case: {show(permute(100, 1000000000000000))}")
    # 2000 random cases from the LCG, as random_case
    # above; the checksum folds in each result's length
    # (so an empty answer still moves it) and then each
    # element.
    seed = 3470
    check = 0
    for _case in range(2000):
        seed, n, k = random_case(seed)
        result = permute(n, k)
        check = fold_check(check, len(result))
        for v in result:
            check = fold_check(check, v)
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
