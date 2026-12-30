# LeetCode #3677: Count Binary Palindromic
# Numbers -- the star arm mirrored in Python.
# Shorter bit lengths contribute their halves
# in closed form; at n's own length every half
# below n's prefix mirrors below n, and the
# prefix's own mirror counts exactly when it
# does not exceed n. Zero counts. The output
# is byte-identical to the Kara arms.
#


MOD = 1000000007


def count_binary_palindromes(n):
    if n == 0:
        return 1
    length = n.bit_length()
    half = (length + 1) // 2
    shift = length - half
    prefix = n >> shift
    m = length - 1
    if m == 0:
        shorter = 0
    elif m % 2 == 0:
        shorter = (1 << (m // 2 + 1)) - 2
    else:
        shorter = 3 * (1 << (m // 2)) - 2
    x = prefix if length % 2 == 0 else prefix // 2
    rev = 0
    for i in range(shift):
        rev = rev * 2 + ((x >> i) & 1)
    pal = (prefix << shift) | rev
    ans = 1 + shorter + (prefix - (1 << (half - 1)))
    if pal <= n:
        ans += 1
    return ans


def fold(check, ans):
    return (check * 131 + ans) % MOD


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    return (37 * t + 11) % 2001


def random_case(rng):
    return rng.next() % 5000


def main():
    cases = [
        9, 0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 15,
        16, 17, 21, 31, 32, 63, 64, 100, 127,
        128, 255, 256, 511, 512, 1000,
    ]
    print(" ".join(
        str(count_binary_palindromes(n))
        for n in cases))
    big = 0
    for t in range(200):
        big = fold(big,
                   count_binary_palindromes(
                       big_case(t)))
    print(f"big case: checksum {big}")
    rng = Lcg(3677)
    check = 0
    for _ in range(1000):
        check = fold(check,
                     count_binary_palindromes(
                         random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
