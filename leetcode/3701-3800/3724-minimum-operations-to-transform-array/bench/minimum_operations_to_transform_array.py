# Bench for LeetCode #3724: the star
# arm on 300 cases generated in the
# loop, each nums1 of 1000 values in
# 1..100000 then nums2 of 1001 values
# in 1..100000, from the LCG seeded
# 3724 (state = (state * 1103515245 +
# 12345) % 2147483648, draw = state /
# 65536), continuing across cases.
# Each case runs the one-pass interval
# scan; generation is inside the
# timed region for every
# implementation. The sink folds each
# answer with fold(check, ans) =
# ((check * 131 + ans) % 1000000007 +
# 1000000007) % 1000000007 and prints
# "300 cases: checksum N".
#


def min_operations(nums1, nums2):
    n = len(nums1)
    target = nums2[n]
    total = 1
    covered = False
    extra = 1000000000
    for i in range(n):
        lo = min(nums1[i], nums2[i])
        hi = max(nums1[i], nums2[i])
        total += hi - lo
        if lo <= target <= hi:
            covered = True
        extra = min(extra,
                    abs(nums1[i] - target))
        extra = min(extra,
                    abs(nums2[i] - target))
    if not covered:
        total += extra
    return total


def main():
    seed = 3724
    check = 0
    for _ in range(300):
        nums1 = []
        for _ in range(1000):
            seed = (seed * 1103515245
                    + 12345) % 2147483648
            nums1.append(1 + seed // 65536
                         % 100000)
        nums2 = []
        for _ in range(1001):
            seed = (seed * 1103515245
                    + 12345) % 2147483648
            nums2.append(1 + seed // 65536
                         % 100000)
        check = ((check * 131
                  + min_operations(
                      nums1, nums2))
                 % 1000000007
                 + 1000000007) % 1000000007
    print(f"300 cases: checksum {check}")


if __name__ == "__main__":
    main()
