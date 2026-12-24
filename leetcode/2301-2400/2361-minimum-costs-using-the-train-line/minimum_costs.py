#!/usr/bin/env python3
# LeetCode #2361: Minimum Costs Using the Train Line --
# Python mirror of the star arm: two-state dynamic programming.
# The state is (reg, exp), the cheapest cost of reaching the
# current stop on each route; you start on the regular route,
# so reg starts at 0 and exp at infinity. The regular state
# can be reached from either route (leaving the express route
# is free), the express state by staying on it or by boarding
# from the regular route and paying express_cost again. The
# answer for a stop is the cheaper of the two states.


def minimum_costs(regular, express, express_cost):
    reg = 0
    exp = 1 << 60
    costs = []
    for r, e in zip(regular, express):
        reg, exp = min(reg, exp) + r, min(reg + express_cost, exp) + e
        costs.append(min(reg, exp))
    return costs


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def show(costs):
    if not costs:
        return "-"
    return ",".join(str(v) for v in costs)


def main():
    shown = [
        show(minimum_costs([1, 6, 9, 5], [5, 2, 3, 10], 8)),
        show(minimum_costs([11, 5, 13], [7, 10, 6], 3)),
        show(minimum_costs([5], [1], 100)),
        show(minimum_costs([5], [1], 3)),
        show(minimum_costs([1, 100, 1], [100, 1, 100], 1)),
        show(minimum_costs([10, 1, 10, 1, 10], [1, 10, 1, 10, 1], 2)),
        show(minimum_costs([3, 3, 3], [3, 3, 3], 5)),
        show(minimum_costs([2, 2, 2, 2], [9, 1, 9, 1], 4)),
        show(minimum_costs([100, 100], [1, 1], 1)),
        show(minimum_costs([], [], 7)),
    ]
    print(" | ".join(shown))
    # the big line: every case of length 1..5 with segment costs
    # in {1, 4} on both routes and a boarding fee of 1 or 3,
    # enumerated by decoding the case number in base 2 -- 2728 cases
    check = 0
    total = 0
    for n in range(1, 6):
        combos = 2 * 4 ** n
        for code in range(combos):
            fee = 1 + 2 * (code % 2)
            rest = code // 2
            regular = []
            for _ in range(n):
                regular.append(1 + 3 * (rest % 2))
                rest //= 2
            express = []
            for _ in range(n):
                express.append(1 + 3 * (rest % 2))
                rest //= 2
            for got in minimum_costs(regular, express, fee):
                total += got
                check = (check * 131 + got) % 1000000007
    print(f"big sweep: 2728 cases, {total} in all, checksum {check}")
    seed = 2361
    check = 0
    total = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 10
        seed, r = next_random(seed)
        fee = 1 + r % 10
        regular = []
        express = []
        for _ in range(n):
            seed, r = next_random(seed)
            regular.append(1 + r % 10)
            seed, r = next_random(seed)
            express.append(1 + r % 10)
        for got in minimum_costs(regular, express, fee):
            total += got
            check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} in all, checksum {check}")


if __name__ == "__main__":
    main()
