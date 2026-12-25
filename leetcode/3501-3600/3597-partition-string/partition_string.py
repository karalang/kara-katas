#!/usr/bin/env python3
# LeetCode #3597: Partition String --
# Python mirror of the star arm. Build
# the current segment one character at a
# time; the moment it is a string that
# has not been seen before, emit it,
# mark it seen in a set, and start a
# fresh segment. A trailing partial
# segment is dropped. The empty string
# answers no segments. The output is
# byte-identical to the Kara arms.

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


def show(ans):
    if not ans:
        return "-"
    return ",".join(ans)


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    n = 1 + rng.next() % 40
    chars = []
    for _ in range(n):
        chars.append(chr(97 + rng.next() % 4))
    return "".join(chars)


def main():
    cases = [
        "abbccccd", "aaaa", "a", "z", "aa",
        "aaa", "abc", "abca", "abab",
        "aaaaa", "aaaaaa", "abcab", "zyx",
        "", "aab", "aaabaaa",
    ]
    print(" ".join(show(partition_string(s))
                   for s in cases))
    big = 0
    alpha = ""
    for _ in range(40):
        alpha += "abcdefghijklmnopqrstuvwxyz"
    big = fold_ans(big, partition_string(alpha))
    a500 = ""
    for _ in range(500):
        a500 += "a"
    big = fold_ans(big, partition_string(a500))
    abc = ""
    for _ in range(300):
        abc += "abc"
    big = fold_ans(big, partition_string(abc))
    print(f"big case: checksum {big}")
    rng = Lcg(3597)
    check = 0
    for _ in range(1000):
        s = random_case(rng)
        check = fold_ans(check,
                         partition_string(s))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
