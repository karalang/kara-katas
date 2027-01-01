# LeetCode #3723: Maximize Sum of
# Squares of Digits -- the star arm
# mirrored in Python. Count form: as
# many 9s as the sum allows, at most
# one partial digit, then zeros; the
# empty string when sum > 9 * num. The
# output is byte-identical to the Kara
# arms.


def maximize_sum_of_squares_of_digits(num, total):
    if total < 0 or total > 9 * num:
        return ""
    nines, rem = divmod(total, 9)
    zeros = num - nines
    out = "9" * nines
    if rem > 0:
        out += str(rem)
        zeros -= 1
    return out + "0" * zeros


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
    cases = [(2, 3), (2, 17), (1, 10), (1, 1), (1, 9), (1, 18), (3, 10), (3, 18), (3, 27), (3, 28), (4, 1), (4, 8), (4, 9), (4, 10), (5, 44), (5, 45), (5, 46), (10, 1), (2, 18), (2, 19), (6, 20), (7, 63), (7, 64), (3, 2)]
    print(" ".join(
        '"' + maximize_sum_of_squares_of_digits(n, s) + '"'
        for n, s in cases))
    rng = Lcg(3723)
    big = 0
    for _ in range(200):
        num = 12 + rng.next() % 9
        total = 1 + rng.next() % 160
        big = fold_str(
            big,
            maximize_sum_of_squares_of_digits(
                num, total))
    print(f"big case: checksum {big}")
    rng = Lcg(3723)
    check = 0
    for _ in range(1000):
        num = 1 + rng.next() % 8
        total = 1 + rng.next() % 80
        check = fold_str(
            check,
            maximize_sum_of_squares_of_digits(
                num, total))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
