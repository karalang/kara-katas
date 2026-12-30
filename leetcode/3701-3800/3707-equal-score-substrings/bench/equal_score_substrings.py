# Bench for LeetCode #3707: the star arm on
# 20000 cases generated in the loop. The LCG
# seeded 3707 -- state = (state * 1103515245 +
# 12345) % 2147483648, draw = state / 65536 --
# continues across cases, and each case is a
# 100-character string (the length ceiling)
# drawn one character at a time over the full
# alphabet (draw % 26); generation is inside
# the timed region for every implementation.
# Each case sums the total, rejects an odd
# total, and walks the prefix toward half the
# total. The sink folds each answer as a bit
# with fold(check, bit), where fold(check, v)
# = (check * 131 + v) % 1000000007, and prints
# "20000 cases: checksum N" (741 of the cases
# answer true).
#


def equal_score_substrings(s):
    if len(s) < 2:
        return False
    total = sum(ord(c) - 96 for c in s)
    if total % 2 == 1:
        return False
    target = total // 2
    prefix = 0
    for c in s[:-1]:
        prefix += ord(c) - 96
        if prefix == target:
            return True
        if prefix > target:
            return False
    return False


def fold(check, val):
    return (check * 131 + val) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    alpha = "abcdefghijklmnopqrstuvwxyz"
    rng = Lcg(3707)
    check = 0
    for _ in range(20000):
        s = "".join(alpha[rng.next() % 26]
                    for _ in range(100))
        check = fold(
            check,
            1 if equal_score_substrings(s)
            else 0)
    print(f"20000 cases: checksum {check}")


if __name__ == "__main__":
    main()
