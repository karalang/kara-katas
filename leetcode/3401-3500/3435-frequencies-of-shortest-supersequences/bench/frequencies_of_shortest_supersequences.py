#!/usr/bin/env python3
# LeetCode #3435 bench -- Python: the star arm
# (doubled sets by increasing size via
# itertools.combinations, Kahn acyclicity check on
# the singles) on 4000 cases from the LCG, each
# with 12..14 letters and 36 random length-2 words.
# The checksum folds in the vector count and every
# entry of every sorted vector. Generation is
# inside the timed region.

from itertools import combinations


def frequencies_of_shortest_supersequences(words):
    letters = sorted({c for w in words for c in w})
    index_of = {c: i for i, c in enumerate(letters)}
    d = len(letters)
    indeg = [0] * d
    forced = 0
    for w in words:
        u, v = index_of[w[0]], index_of[w[1]]
        if u == v:
            forced |= 1 << u
        else:
            indeg[v] |= 1 << u

    def acyclic(doubled):
        alive = ((1 << d) - 1) & ~doubled
        while alive:
            progressed = False
            for i in range(d):
                if alive >> i & 1 and indeg[i] & alive == 0:
                    alive -= 1 << i
                    progressed = True
            if not progressed:
                return False
        return True

    opt = [i for i in range(d) if not forced >> i & 1]
    for k in range(len(opt) + 1):
        results = []
        for comb in combinations(opt, k):
            doubled = forced
            for i in comb:
                doubled |= 1 << i
            if acyclic(doubled):
                vec = [0] * 26
                for i, c in enumerate(letters):
                    vec[ord(c) - 97] = 1 + (doubled >> i & 1)
                results.append(vec)
        if results:
            return sorted(results)
    return []



def fold_ans(check, ans):
    check = (check * 131 + len(ans)) % 1000000007
    for v in ans:
        for x in v:
            check = (check * 131 + x) % 1000000007
    return check


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3435
    check = 0
    for _q in range(4000):
        seed, r = next_random(seed)
        d = 12 + r % 3
        words = []
        for _w in range(36):
            seed, r = next_random(seed)
            u = r % d
            seed, r = next_random(seed)
            words.append(chr(97 + u) + chr(97 + r % d))
        check = fold_ans(check, frequencies_of_shortest_supersequences(words))
    print(f"4000 queries: checksum {check}")


if __name__ == "__main__":
    main()
