# Bench for LeetCode #3714: the star arm
# on 20 cases generated in the loop, each a
# 20000-character string over 'a'..'c' from
# the LCG seeded 3714 (state = (state *
# 1103515245 + 12345) % 2147483648, draw =
# state / 65536), continuing across cases.
# Each case splits by distinct count:
# longest run, per-pair prefix-difference
# maps with the third character as barrier,
# and a map from the pair of prefix
# differences to its first position;
# generation is inside the timed region for
# every implementation. The sink folds each
# answer with fold(check, ans) =
# (check * 131 + ans) % 1000000007 and
# prints "20 cases: checksum N".



def pair_best(s, x, y):
    first = {0: -1}
    diff = 0
    best = 0
    for i, ch in enumerate(s):
        if ch != x and ch != y:
            first = {0: i}
            diff = 0
        else:
            diff += 1 if ch == x else -1
            if diff in first:
                best = max(best, i - first[diff])
            else:
                first[diff] = i
    return best


def longest_balanced(s):
    best = 0
    run = 0
    for i, ch in enumerate(s):
        run = run + 1 if i > 0 and ch == s[i - 1] else 1
        best = max(best, run)
    for x, y in (("a", "b"), ("a", "c"), ("b", "c")):
        best = max(best, pair_best(s, x, y))
    first = {(0, 0): -1}
    ca = cb = cc = 0
    for i, ch in enumerate(s):
        if ch == "a":
            ca += 1
        elif ch == "b":
            cb += 1
        else:
            cc += 1
        key = (ca - cb, ca - cc)
        if key in first:
            best = max(best, i - first[key])
        else:
            first[key] = i
    return best


def main():
    letters = "abc"
    seed = 3714
    check = 0
    for _ in range(20):
        chars = []
        for _ in range(20000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            chars.append(letters[seed // 65536 % 3])
        check = (check * 131
                 + longest_balanced("".join(chars))) % 1000000007
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
