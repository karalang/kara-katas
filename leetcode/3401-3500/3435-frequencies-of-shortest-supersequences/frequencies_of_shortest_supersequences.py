#!/usr/bin/env python3
# LeetCode #3435: Frequencies of Shortest
# Supersequences -- Python mirror of the star arm:
# enumerate doubled sets by increasing size
# (itertools.combinations, the Python spelling of
# the Kara arm's Gosper mask walk) and Kahn-check
# the subgraph induced on the non-doubled letters.
# Self words aa force a into every doubled set.
# Vectors are sorted lexicographically.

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


def show_one(vec):
    last = max((i for i, x in enumerate(vec) if x), default=0)
    return "".join(str(x) for x in vec[: last + 1])


def show(ans):
    return ";".join(show_one(v) for v in ans)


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
    f = frequencies_of_shortest_supersequences
    shown = [
        show(f(["ab", "ba"])),
        show(f(["aa", "ac"])),
        show(f(["aa", "bb", "cc"])),
        show(f([])),
        show(f(["ab"])),
        show(f(["aa"])),
        show(f(["ab", "bc"])),
        show(f(["ab", "bc", "ca"])),
        show(f(["ab", "ba", "cd", "dc"])),
        show(f(["ab", "ba", "ac", "ca"])),
        show(f(["aa", "ab", "ba"])),
        show(f(["ab", "ba", "ac", "ca", "bc", "cb"])),
        show(f(["ba", "cb"])),
        show(f(["ab", "ac", "ad"])),
        show(f(["az", "za"])),
    ]
    print(" | ".join(shown))
    # the big case: 16 letters, words i -> i + 1 and
    # i -> i + 4 (mod 16); count, length, first, last.
    big = []
    for i in range(16):
        big.append(chr(97 + i) + chr(97 + (i + 1) % 16))
        big.append(chr(97 + i) + chr(97 + (i + 4) % 16))
    big_ans = f(big)
    print(
        f"big case: {len(big_ans)} vectors, length {sum(big_ans[0])}, "
        f"first {show_one(big_ans[0])}, last {show_one(big_ans[-1])}"
    )
    # 2000 random cases: alphabet 2..6, 0..11 words.
    seed = 3435
    check = 0
    for _case in range(2000):
        seed, r = next_random(seed)
        a = 2 + r % 5
        seed, r = next_random(seed)
        w = r % 12
        words = []
        for _v in range(w):
            seed, r = next_random(seed)
            u = r % a
            seed, r = next_random(seed)
            words.append(chr(97 + u) + chr(97 + r % a))
        check = fold_ans(check, f(words))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
