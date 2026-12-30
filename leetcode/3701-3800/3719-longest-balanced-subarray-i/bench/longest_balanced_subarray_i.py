# Bench for LeetCode #3719: the star
# arm on 40 cases generated in the
# loop, each 500 values in 1..100000
# from the LCG seeded 3719 (state =
# (state * 1103515245 + 12345) %
# 2147483648, draw = state // 65536),
# continuing across cases. The wide
# value range keeps almost every value
# distinct, so the distinct-even minus
# distinct-odd difference walks and
# the early stop cannot fire until
# late; generation is inside the timed
# region for every implementation. The
# sink folds each answer with
# fold(check, ans) = (check * 131 +
# ans) % 1000000007 and prints
# "40 cases: checksum N".



def longest_balanced(nums):
    n = len(nums)
    best = 0
    for left in range(n):
        if n - left <= best:
            break
        seen = set()
        diff = 0
        for right in range(left, n):
            x = nums[right]
            if x not in seen:
                seen.add(x)
                diff += 1 if x % 2 == 0 else -1
            if diff == 0:
                best = max(best, right - left + 1)
    return best


def main():
    seed = 3719
    check = 0
    for _ in range(40):
        nums = []
        for _ in range(500):
            seed = (seed * 1103515245
                    + 12345) % 2147483648
            nums.append(1 + seed // 65536 % 100000)
        check = (check * 131
                 + longest_balanced(nums)) % 1000000007
    print(f"40 cases: checksum {check}")


if __name__ == "__main__":
    main()
