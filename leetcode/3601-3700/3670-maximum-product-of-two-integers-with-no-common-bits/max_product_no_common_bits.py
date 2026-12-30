# LeetCode #3670: Maximum Product of Two
# Integers With No Common Bits -- the star
# arm mirrored in Python. Seed dp[mask] with
# mask when that value is present, run the
# blocked SOS DP so dp[mask] becomes the
# largest present submask of mask, then
# answer max(x * dp[full ^ x]). The width is
# the bit length of the largest value. The
# output is byte-identical to the Kara arms.
#


def max_product_no_common_bits(nums):
    max_val = max(nums, default=0)
    width = max_val.bit_length()
    size = 1 << width
    dp = [0] * size
    for x in nums:
        dp[x] = x
    for bit in range(width):
        step = 1 << bit
        for base in range(0, size, 2 * step):
            for mask in range(base + step,
                              base + 2 * step):
                if dp[mask - step] > dp[mask]:
                    dp[mask] = dp[mask - step]
    full = size - 1
    best = 0
    for x in nums:
        cand = x * dp[full ^ x]
        if cand > best:
            best = cand
    return best


def fold(check, x):
    return (check * 131 + x) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    n = 2 + t % 99
    return [(37 * t + 53 * i) % 2047 + 1
            for i in range(n)]


def random_case(rng):
    n = 2 + rng.next() % 19
    return [1 + rng.next() % 255
            for _ in range(n)]


def main():
    cases = [
        [1, 2, 3, 4, 5, 6, 7],
        [5, 6, 4],
        [64, 8, 32],
        [],
        [7],
        [1, 1],
        [1, 2],
        [7, 8, 9],
        [10, 5, 12, 3],
        [6, 10, 15],
        [8, 7, 16, 15],
        [1, 2, 4, 8, 16, 32],
        [12, 10, 9, 6],
        [100, 27, 56, 7],
        [2, 2, 2],
        [999999, 1],
        [1000000, 48575],
        [65536, 65535],
    ]
    print(" | ".join(
        str(max_product_no_common_bits(nums))
        for nums in cases))
    big = 0
    for t in range(200):
        big = fold(
            big,
            max_product_no_common_bits(
                big_case(t)))
    print(f"big case: checksum {big}")
    rng = Lcg(3670)
    check = 0
    for _ in range(1000):
        check = fold(
            check,
            max_product_no_common_bits(
                random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
