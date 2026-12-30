# Bench for LeetCode #3712: the star arm
# on 2000 cases generated in the loop, each
# 2000 values uniform in 1..100 and a k in
# 1..10 drawn after the values, from the
# LCG seeded 3712 (state = (state *
# 1103515245 + 12345) % 2147483648, draw =
# state / 65536), continuing across cases.
# Each case counts frequencies in a hash
# map and sums value * freq over
# frequencies divisible by k; generation
# is inside the timed region for every
# implementation. The sink folds each
# answer with fold(check, ans) =
# (check * 131 + ans) % 1000000007 and
# prints "2000 cases: checksum N".



def sum_divisible_by_k(nums, k):
    if k <= 0:
        return 0
    counts = {}
    for x in nums:
        counts[x] = counts.get(x, 0) + 1
    ans = 0
    for value, freq in counts.items():
        if freq % k == 0:
            ans += value * freq
    return ans


def main():
    seed = 3712
    check = 0
    for _ in range(2000):
        nums = []
        for _ in range(2000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            nums.append(1 + seed // 65536 % 100)
        seed = (seed * 1103515245 + 12345) % 2147483648
        k = 1 + seed // 65536 % 10
        check = (check * 131
                 + sum_divisible_by_k(nums, k)) % 1000000007
    print(f"2000 cases: checksum {check}")


if __name__ == "__main__":
    main()
