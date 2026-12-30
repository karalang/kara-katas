# LeetCode #3717: Minimum Operations to
# Make the Array Beautiful -- the star
# arm mirrored in Python. Sparse DP over
# reachable ending values: each state
# (pre, cost) may end the next x at any
# multiple of pre at least x, up to
# 2 * max(nums), keeping the cheapest
# cost per ending value. The output is
# byte-identical to the Kara arms.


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


def fold(check, val):
    return (check * 131 + val) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_array(length, top, rng):
    return [1 + rng.next() % top
            for _ in range(length)]


def main():
    cases = [[3, 7, 9], [1, 1, 1], [4],
             [6, 13, 24], [3, 5, 9], [2, 3, 4],
             [50, 49, 48], [49, 50], [50, 1, 50],
             [1, 50, 49, 48], [7], [1], [50],
             [2, 1], [3, 1, 1], [10, 15, 25],
             [6, 10, 15], [4, 6, 9],
             [5, 7, 11, 13], [50, 50, 50],
             [1, 2, 3, 4, 5], [5, 4, 3, 2, 1],
             [49, 1, 49, 1, 49], []]
    print(" ".join(str(min_operations(c))
                   for c in cases))
    rng = Lcg(3717)
    big = 0
    for _ in range(200):
        big = fold(big, min_operations(
            gen_array(30, 50, rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3717)
    check = 0
    for _ in range(1000):
        length = 1 + rng.next() % 8
        check = fold(check, min_operations(
            gen_array(length, 12, rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
