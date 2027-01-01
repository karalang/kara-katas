# LeetCode #3726: Remove Zeros in
# Decimal Representation -- the star
# arm mirrored in Python. String
# filter: keep every character of
# str(n) that is not '0' and parse
# the kept text back to int. The
# output is byte-identical to the
# Kara arms.


def remove_zeros(n):
    kept = "".join(
        c for c in str(n) if c != "0")
    return int(kept)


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


def gen_n(digits, rng):
    n = 1 + rng.next() % 9
    for _ in range(1, digits):
        r = rng.next()
        d = 0 if r % 4 == 0 else 1 + r % 9
        n = n * 10 + d
    return n


def main():
    cases = [1020030, 105, 999, 1, 10, 100, 101, 1000, 1001, 12345, 1000000000000000, 909090909090909, 100200300400500, 700000000000000, 999999999999999, 100000000000001, 2050, 50005, 1000000007, 304050607080900]
    print(" ".join(
        str(remove_zeros(n)) for n in cases))
    rng = Lcg(3726)
    big = 0
    for _ in range(200):
        n = gen_n(15, rng)
        big = fold(big, remove_zeros(n))
    print(f"big case: checksum {big}")
    rng = Lcg(3726)
    check = 0
    for _ in range(1000):
        digits = 1 + rng.next() % 15
        n = gen_n(digits, rng)
        check = fold(check, remove_zeros(n))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
