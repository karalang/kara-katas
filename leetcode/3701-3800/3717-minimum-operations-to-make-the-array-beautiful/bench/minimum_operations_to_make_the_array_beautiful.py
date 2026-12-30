# Bench for LeetCode #3717: the star
# arm on 300 cases generated in the
# loop, each an array of length 100
# with values in 1..50 from the LCG
# seeded 3717 (state = (state *
# 1103515245 + 12345) % 2147483648,
# draw = state / 65536), continuing
# across cases. Each case runs the
# sparse DP over reachable ending
# values; generation is inside the
# timed region for every
# implementation. The sink folds each
# answer with fold(check, ans) =
# (check * 131 + ans) % 1000000007 and
# prints "300 cases: checksum N".



def min_operations(nums):
    n = len(nums)
    if n <= 1:
        return 0
    cap = 2 * max(nums)
    vals = [nums[0]]
    costs = [0]
    for i in range(1, n):
        x = nums[i]
        next_vals = []
        next_costs = []
        for s in range(len(vals)):
            pre = vals[s]
            cur = (x + pre - 1) // pre * pre
            while cur <= cap:
                cost = costs[s] + cur - x
                at = -1
                for t in range(len(next_vals)):
                    if next_vals[t] == cur:
                        at = t
                if at < 0:
                    next_vals.append(cur)
                    next_costs.append(cost)
                elif cost < next_costs[at]:
                    next_costs[at] = cost
                cur += pre
        vals = next_vals
        costs = next_costs
    return min(costs)


def main():
    seed = 3717
    check = 0
    for _ in range(300):
        a = []
        for _t in range(100):
            seed = (seed * 1103515245
                    + 12345) % 2147483648
            a.append(1 + seed // 65536 % 50)
        check = (check * 131
                 + min_operations(a)) % 1000000007
    print(f"300 cases: checksum {check}")


if __name__ == "__main__":
    main()
