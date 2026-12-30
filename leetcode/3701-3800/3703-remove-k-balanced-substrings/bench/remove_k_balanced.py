# Bench for LeetCode #3703: the star arm on
# 2000 cases generated in the loop. The LCG
# seeded 3703 -- state = (state * 1103515245
# + 12345) % 2147483648, draw = state /
# 65536 -- continues across cases, and each
# case draws 2000 characters one at a time
# (draw % 2 == 0 gives '(', else ')', so
# runs form naturally) with k = 3 fixed;
# generation is inside the timed region for
# every implementation. The sink folds each
# answer string with fold_str: first
# fold(check, len), then fold(acc, code)
# for each character code in order, where
# fold(check, v) = (check * 131 + v) %
# 1000000007, and prints "2000 cases:
# checksum N".
#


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


def main():
    rng = Lcg(3703)
    check = 0
    for _ in range(2000):
        s = "".join(
            "(" if rng.next() % 2 == 0 else ")"
            for _ in range(2000))
        check = fold_str(check,
                         remove_substring(s, 3))
    print(f"2000 cases: checksum {check}")


if __name__ == "__main__":
    main()
