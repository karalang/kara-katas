# LeetCode #3703: Remove K-Balanced
# Substrings -- the star arm mirrored in
# Python. Given s of '(' and ')' and k, a
# k-balanced substring is '(' * k + ')' * k;
# repeatedly remove all non-overlapping
# k-balanced substrings until none remains.
# The run-length stack holds (char, count)
# pairs; each input run merges into the top
# run, then k is cut from an adjacent
# '(' run / ')' run pair while both counts
# reach k, dropping exhausted runs and
# merging same-character runs the cut
# exposes. The output is byte-identical to
# the Kara arms.


def remove_substring(s, k):
    if k <= 0:
        return s
    stack = []
    i = 0
    while i < len(s):
        c = s[i]
        count = 1
        i += 1
        while i < len(s) and s[i] == c:
            count += 1
            i += 1
        if stack and stack[-1][0] == c:
            stack[-1][1] += count
        else:
            stack.append([c, count])
        reducing = True
        while reducing:
            reducing = False
            if len(stack) >= 2:
                if stack[-1][0] == stack[-2][0]:
                    stack[-2][1] += stack[-1][1]
                    stack.pop()
                    reducing = True
                elif (stack[-2][0] == "("
                        and stack[-1][0] == ")"
                        and stack[-2][1] >= k
                        and stack[-1][1] >= k):
                    stack[-2][1] -= k
                    stack[-1][1] -= k
                    if stack[-2][1] == 0:
                        del stack[-2]
                    if stack and stack[-1][1] == 0:
                        stack.pop()
                    reducing = True
    return "".join(c * n for c, n in stack)


def fold(check, val):
    return (check * 131 + val) % 1000000007


def fold_str(check, s):
    acc = fold(check, len(s))
    for c in s:
        acc = fold(acc, ord(c))
    return acc


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_string(length, rng):
    return "".join(
        "(" if rng.next() % 2 == 0 else ")"
        for _ in range(length))


def big_case(rng):
    s = gen_string(60, rng)
    k = 1 + rng.next() % 3
    return (s, k)


def random_case(rng):
    length = 2 + rng.next() % 15
    s = gen_string(length, rng)
    k = 1 + rng.next() % 3
    return (s, k)


def main():
    cases = [
        ("(())", 1),
        ("(()(", 1),
        ("((()))()()()", 3),
        ("()", 1),
        (")(", 1),
        ("((()))", 2),
        ("((()))", 3),
        ("(()())", 1),
        ("(()())", 2),
        (")()()(", 1),
        ("(((())))", 2),
        ("((()))((()))", 3),
        ("((()))((()))", 2),
        ("((())))", 3),
        ("()()()", 2),
        ("()()()", 1),
        ("((((", 2),
        ("))))", 2),
        ("(())", 5),
        ("", 1),
        ("(", 1),
        (")", 1),
        ("()", 0),
        ("(" * 10 + ")" * 10, 3),
        ("(" * 10 + ")" * 10, 5),
        ("(()))(", 1),
        ("((())())", 2),
        (")())(()", 1),
        ("((())", 1),
    ]
    print("|".join(
        remove_substring(s, k)
        for s, k in cases))
    rng = Lcg(3703)
    big = 0
    for _ in range(200):
        big = fold_str(big, remove_substring(
            *big_case(rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3703)
    check = 0
    for _ in range(1000):
        check = fold_str(check,
                         remove_substring(
                             *random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
