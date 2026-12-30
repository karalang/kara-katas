# LeetCode #3681: Maximum XOR of
# Subsequences -- the star arm mirrored in
# Python. An element in both subsequences
# cancels in X XOR Y, so the achievable
# values are exactly the subset XORs of
# nums; a linear basis indexed by leading
# bit, reduced with bit_length, plus the
# descending greedy pass gives the maximum.
# The output is byte-identical to the Kara
# arms.


MOD = 1000000007


def max_xor_subsequences(nums):
    basis = [0] * 31
    for v in nums:
        x = v
        while x > 0:
            b = x.bit_length() - 1
            if basis[b] == 0:
                basis[b] = x
                break
            x ^= basis[b]
    ans = 0
    for b in range(30, -1, -1):
        ans = max(ans, ans ^ basis[b])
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
    n = 4 + t % 5
    return [((37 * i + 11 * t + 17 * i * t)
             * 1234567) % 1000000001
            for i in range(n)]


def random_case(rng):
    n = 1 + rng.next() % 8
    cap = [2, 16, 256, 32768][rng.next() % 4]
    return [rng.next() % cap
            for _ in range(n)]


def main():
    cases = [
        [1, 2, 3],
        [5, 2],
        [],
        [0],
        [0, 0],
        [7],
        [7, 7],
        [8, 1, 2],
        [8, 8, 8],
        [1, 2, 4, 8, 16],
        [10, 10, 10, 10],
        [1000000000, 1000000000],
        [1000000000, 999999999],
        [536870912, 536870911],
        [3, 3, 3],
        [6, 10, 15],
        [12, 7, 9, 14],
        [0, 5, 0, 5],
        [255, 15, 240],
        [1000000000, 0, 0],
        [1, 2, 3, 4, 5, 6, 7, 8],
        [9, 9, 9, 9, 9],
    ]
    shown = [str(max_xor_subsequences(nums))
             for nums in cases]
    print(" ".join(shown))
    big = 0
    for t in range(200):
        big = fold(big, max_xor_subsequences(
            big_case(t)))
    print(f"big case: checksum {big}")
    rng = Lcg(3681)
    check = 0
    for _ in range(1000):
        check = fold(check,
                     max_xor_subsequences(
                         random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
