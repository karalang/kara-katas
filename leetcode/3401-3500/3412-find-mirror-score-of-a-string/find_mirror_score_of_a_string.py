#!/usr/bin/env python3
# LeetCode #3412: Find Mirror Score of a String --
# Python mirror of the star arm: one stack of unmatched
# indices per letter. Scanning left to right, the
# closest unmatched mirror of the current letter is the
# top of the mirror letter's stack; popping it marks
# that index used, and the current index is marked by
# the pairing itself and never pushed. When the mirror
# stack is empty the current index waits on its own
# letter's stack. O(n) time, O(n) space worst case.


def find_mirror_score(s):
    stacks = [[] for _ in range(26)]
    score = 0
    for i, ch in enumerate(s.encode()):
        c = ch - 97
        if stacks[25 - c]:
            score += i - stacks[25 - c].pop()
        else:
            stacks[c].append(i)
    return score


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_string(seed, n, m):
    letters = "azbycxdw"
    chars = []
    for _ in range(n):
        seed, r = next_random(seed)
        chars.append(letters[r % m])
    return seed, "".join(chars)


def main():
    shown = [
        find_mirror_score("aczzx"),
        find_mirror_score("abcdef"),
        find_mirror_score(""),
        find_mirror_score("a"),
        find_mirror_score("az"),
        find_mirror_score("za"),
        find_mirror_score("aa"),
        find_mirror_score("azza"),
        find_mirror_score("abyz"),
        find_mirror_score("aazz"),
        find_mirror_score("zzaa"),
        find_mirror_score("abcxyz"),
        find_mirror_score("azby"),
        find_mirror_score("mn"),
        find_mirror_score("azazaz"),
        find_mirror_score("aaazzz"),
        find_mirror_score("acx"),
        find_mirror_score("xca"),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: 500 copies of 'a' then 500 of 'z',
    # pairing at distances 1, 3, 5, ..., 999 = 500^2.
    big = "a" * 500 + "z" * 500
    print(f"big case: {find_mirror_score(big)}")
    # 2000 random cases: length 1..14 over the first
    # 1..8 letters of "azbycxdw".
    seed = 3412
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 14
        seed, r = next_random(seed)
        m = 1 + r % 8
        seed, s = random_string(seed, n, m)
        check = fold_check(check, find_mirror_score(s))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
