#!/usr/bin/env python3
# Bench for LeetCode #3597: the star arm
# on 20 cases of 100000 lowercase
# letters each (the constraint ceiling
# length), generated in the loop.
# Letters are uniform in "a".."z" from
# the LCG seeded 3597 -- state = (state
# * 1103515245 + 12345) % 2147483648,
# draw = state / 65536, letter = "a" +
# draw % 26 -- with the state carried
# across cases, so each case is a fresh
# ceiling-length string and the seen set
# starts empty for every case.
# Generation is inside the timed region
# for every implementation. The sink
# folds every answer as check = (check *
# 131 + got) % 1000000007, folding first
# the segment count, then for each
# segment its length and its letter
# codes ("a" is 1, up to "z" is 26), and
# prints "20 cases: checksum N".


def partition_string(s):
    seen = set()
    ans = []
    cur = ""
    for c in s:
        cur += c
        if cur not in seen:
            seen.add(cur)
            ans.append(cur)
            cur = ""
    return ans


def fold(check, got):
    return (check * 131 + got) % 1000000007


def fold_ans(check, ans):
    c = fold(check, len(ans))
    for seg in ans:
        c = fold(c, len(seg))
        for ch in seg:
            c = fold(c, ord(ch) - 96)
    return c


def main():
    state = 3597
    check = 0
    for _case in range(20):
        chars = []
        for _i in range(100000):
            state = (state * 1103515245 + 12345) \
                % 2147483648
            k = (state // 65536) % 26
            chars.append(chr(97 + k))
        s = "".join(chars)
        check = fold_ans(check,
                         partition_string(s))
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
