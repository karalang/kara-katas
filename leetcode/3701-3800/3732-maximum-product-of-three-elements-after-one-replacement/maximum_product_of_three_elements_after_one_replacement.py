# LeetCode #3732: Maximum Product of Three
# Elements After One Replacement -- the star
# arm mirrored in Python. One pass keeping the
# two largest absolute values, multiplied by
# 100000 (the replacement's sign is chosen to
# match the kept pair). The output is byte-
# identical to the Kara arms.


def max_product(nums):
    if len(nums) < 3:
        return 0
    top = second = 0
    for v in nums:
        x = abs(v)
        if x > top:
            second, top = top, x
        elif x > second:
            second = x
    return top * second * 100000


def fold(check, val):
    return ((check * 131 + val) % 1000000007
            + 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_big(n, rng):
    out = []
    for _ in range(n):
        a = rng.next()
        b = rng.next()
        out.append((a * 32768 + b) % 200001
                   - 100000)
    return out


def gen_small(n, rng):
    return [rng.next() % 21 - 10
            for _ in range(n)]


def main():
    cases = [[ -5, 7, 0], [-4, -2, -1, -3], [0, 10, 0], [0, 0, 0], [1, 2, 3], [-1, -2, -3], [100000, 100000, 100000], [-100000, 100000, 0], [-100000, -99999, 1], [5, -5, 5, -5], [0, 0, 100000], [0, 1, -1], [-7, 2, -5, 4], [3, 3, 3], [-3, 0, 0, 0], [99999, 99998, 99997], [1, -100000, 2, -99999], [10, -20, 30, -40, 50], [6, -6, 0, 1], []]
    print(" ".join(
        str(max_product(c)) for c in cases))
    rng = Lcg(3732)
    big = 0
    for _ in range(200):
        big = fold(big, max_product(
            gen_big(20, rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3732)
    check = 0
    for _ in range(1000):
        n = 3 + rng.next() % 8
        check = fold(check, max_product(
            gen_small(n, rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
