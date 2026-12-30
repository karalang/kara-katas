# Bench for LeetCode #3718: the star
# arm on 6000 cases generated in the
# loop, each 100 values in 1..100 and a
# k in 1..20 from the LCG seeded 3718
# (state = (state * 1103515245 + 12345)
# % 2147483648, draw = state // 65536),
# continuing across cases; k is drawn
# after the values. Each case builds a
# set of the values and walks the
# multiples of k to the first missing
# one; generation is inside the timed
# region for every implementation. The
# sink folds each answer with
# fold(check, ans) = (check * 131 + ans)
# % 1000000007 and prints
# "6000 cases: checksum N".



def smallest_missing_multiple(nums, k):
    seen = set(nums)
    m = k
    while m in seen:
        m += k
    return m


def main():
    seed = 3718
    check = 0
    for _ in range(6000):
        nums = []
        for _ in range(100):
            seed = (seed * 1103515245
                    + 12345) % 2147483648
            nums.append(1 + seed // 65536 % 100)
        seed = (seed * 1103515245
                + 12345) % 2147483648
        k = 1 + seed // 65536 % 20
        check = (check * 131
                 + smallest_missing_multiple(
                     nums, k)) % 1000000007
    print(f"6000 cases: checksum {check}")


if __name__ == "__main__":
    main()
