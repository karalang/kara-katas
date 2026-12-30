# Bench for LeetCode #3722: the star
# arm on 300 cases generated in the
# loop, each 1000 values in -10..10,
# then m in 1..3 and k in 1..20, from
# the LCG seeded 3722 (state =
# (state * 1103515245 + 12345) %
# 2147483648, draw = state / 65536),
# continuing across cases. Each case
# runs the prefix-sum DP over segment
# count with a running best of
# prev[s] - prefix[s]; generation is
# inside the timed region for every
# implementation. The sink folds each
# answer with fold(check, ans) =
# ((check * 131 + ans) % 1000000007 +
# 1000000007) % 1000000007 and prints
# "300 cases: checksum N".




def sum_of_k_subarrays(nums, k, m):
    n = len(nums)
    neg = -400000000000000
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + nums[i]
    prev = [0] * (n + 1)
    for _ in range(k):
        cur = [neg] * (n + 1)
        best = neg
        for i in range(n + 1):
            if i >= m:
                s = i - m
                if prev[s] != neg:
                    cand = prev[s] - prefix[s]
                    if cand > best:
                        best = cand
            if i > 0:
                cur[i] = cur[i - 1]
            if best != neg:
                cand = prefix[i] + best
                if cand > cur[i]:
                    cur[i] = cand
        prev = cur
    return prev[n]


def main():
    seed = 3722
    check = 0
    for _ in range(300):
        nums = []
        for _ in range(1000):
            seed = (seed * 1103515245
                    + 12345) % 2147483648
            nums.append(seed // 65536 % 21
                        - 10)
        seed = (seed * 1103515245
                + 12345) % 2147483648
        m = 1 + seed // 65536 % 3
        seed = (seed * 1103515245
                + 12345) % 2147483648
        k = 1 + seed // 65536 % 20
        check = ((check * 131
                  + sum_of_k_subarrays(
                      nums, k, m))
                 % 1000000007
                 + 1000000007) % 1000000007
    print(f"300 cases: checksum {check}")


if __name__ == "__main__":
    main()
