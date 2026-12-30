# LeetCode #3667: Sort Array by Absolute
# Value -- the star arm mirrored in Python.
# Rearrange nums in non-decreasing order of
# absolute value; ties in absolute value are
# canonicalized to the smaller value first,
# the pair (abs(x), x) ascending, which the
# statement accepts (either order is valid
# there) and which makes every arm agree
# element for element. The output is byte-
# identical to the Kara arms.
#


def sort_by_absolute_value(nums):
    return sorted(nums,
                  key=lambda x: (abs(x), x))


def fold(check, x):
    return (check * 131 + (x + 100)) % 1000000007


def fold_all(check, out):
    for x in out:
        check = fold(check, x)
    return check


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    n = 1 + t % 100
    return [(37 * t + 53 * i) % 201 - 100
            for i in range(n)]


def random_case(rng):
    n = 1 + rng.next() % 20
    return [rng.next() % 41 - 20
            for _ in range(n)]


def format_case(out):
    if not out:
        return "[]"
    return " ".join(str(x) for x in out)


def main():
    cases = [
        [3, -1, -4, 1, 5],
        [-100, 100],
        [-4, -1, 3, 2],
        [],
        [0],
        [7],
        [-7],
        [5, -5],
        [0, 0, 0],
        [10, -1, 0, 2, -2],
        [0, -1, 2, -3],
        [100, -99, 50, -1, 0],
        [-5, -1, -3],
        [5, 1, 3],
        [2, -2, 2, -2, 0],
        [100, -100, 0, 99, -99],
        [1000000000, -999999999, 1],
        [-1, 1, -1, 1],
    ]
    print(" | ".join(
        format_case(sort_by_absolute_value(nums))
        for nums in cases))
    big = 0
    for t in range(200):
        big = fold_all(
            big,
            sort_by_absolute_value(big_case(t)))
    print(f"big case: checksum {big}")
    rng = Lcg(3667)
    check = 0
    for _ in range(1000):
        check = fold_all(
            check,
            sort_by_absolute_value(
                random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
