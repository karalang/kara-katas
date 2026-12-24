#!/usr/bin/env python3
# LeetCode #3470 bench -- Python: the star arm
# (lexicographic construction with a capped factorial
# table) on 2000 queries from the LCG, n in 90..100
# and k in 1..10^15, at the top of the constraint
# range so the capped counts are the work. Generation
# is inside the timed region; the checksum folds in
# each result's length and then each element.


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



def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3470
    check = 0
    for _query in range(2000):
        seed, r = next_random(seed)
        n = 90 + r % 11
        seed, a = next_random(seed)
        seed, b = next_random(seed)
        seed, c = next_random(seed)
        seed, d = next_random(seed)
        raw = ((a * 32768 + b) * 32768 + c) * 32768 + d
        k = 1 + raw % 1000000000000000
        result = permute(n, k)
        check = (check * 131 + len(result)) % 1000000007
        for v in result:
            check = (check * 131 + v) % 1000000007
    print(f"2000 queries: checksum {check}")


if __name__ == "__main__":
    main()
