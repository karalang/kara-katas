# LeetCode #3697: Compute Decimal
# Representation -- the star arm mirrored
# in Python. Given a positive integer n,
# express it as a sum of base-10 components
# (exactly one non-zero digit) using the
# fewest components possible, returned in
# descending order; 0 answers []. Digits
# are peeled from the right with % 10 and
# // 10, tracking the place value, each
# non-zero digit pushes digit * place, and
# the ascending collection is reversed.
# The output is byte-identical to the Kara
# arms.


def decimal_representation(n):
    ans = []
    place = 1
    while n > 0:
        digit = n % 10
        if digit != 0:
            ans.append(digit * place)
        n //= 10
        place *= 10
    ans.reverse()
    return ans


def fold(check, val):
    return (check * 131 + val) % 1000000007


def fold_all(check, out):
    acc = fold(check, len(out))
    for x in out:
        acc = fold(acc, x)
    return acc


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(rng):
    return 1 + (rng.next() * 32768
                + rng.next()) % 1000000000


def random_case(rng):
    digits = 1 + rng.next() % 9
    n = 1 + rng.next() % 9
    for _ in range(1, digits):
        n = n * 10 + rng.next() % 10
    return n


def format_case(out):
    if not out:
        return "[]"
    return " ".join(str(x) for x in out)


def main():
    cases = [
        537, 102, 6, 0, 1, 9, 10, 100, 101,
        110, 20, 700, 4062, 1002003,
        123456789, 999999999, 1000000000,
        100000001, 909090909, 500000000,
        900000009, 111111111,
    ]
    print(" | ".join(
        format_case(decimal_representation(n))
        for n in cases))
    rng = Lcg(3697)
    big = 0
    for _ in range(200):
        big = fold_all(big,
                       decimal_representation(
                           big_case(rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3697)
    check = 0
    for _ in range(1000):
        check = fold_all(check,
                         decimal_representation(
                             random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
