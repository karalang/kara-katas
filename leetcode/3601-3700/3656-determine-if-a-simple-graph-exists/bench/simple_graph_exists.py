#!/usr/bin/env python3
# Bench for LeetCode #3656: the star
# arm on 60 cases generated in the
# loop. Each case has n = 20000
# degrees drawn from the LCG seeded
# 3656 -- state = (state * 1103515245
# + 12345) % 2147483648, draw = state
# / 65536 -- continuing across cases,
# each degree draw % 1000. If a case's
# degree sum is odd, its first degree
# is bumped by one during generation,
# so no case exits early on parity:
# every case pays the descending sort
# and the full Erdos-Gallai scan, and
# in fact every case is graphical
# (degrees capped at 1000 on 20000
# vertices leave every inequality
# slack), so the sink folds sixty 1s.
# Generation is inside the timed
# region for every implementation. The
# sink folds every answer as check =
# (check * 131 + (ans ? 1 : 0)) %
# 1000000007 and prints "60 cases:
# checksum N".



def simple_graph_exists(degrees):
    n = len(degrees)
    total = 0
    for x in degrees:
        if x < 0:
            return False
        total += x
    if total % 2 != 0:
        return False
    d = sorted(degrees, reverse=True)
    lhs = 0
    suffix1 = total
    suffix2 = 0
    i = n - 1
    for k in range(1, n + 1):
        lhs += d[k - 1]
        suffix1 -= d[k - 1]
        while i >= 0 and d[i] < k:
            suffix2 += d[i]
            i -= 1
        if i - k + 1 > 0:
            rhs = (k * (k - 1)
                   + (i - k + 1) * k + suffix2)
        else:
            rhs = k * (k - 1) + suffix1
        if lhs > rhs:
            return False
    return True


def main():
    state = 3656
    check = 0
    for _case in range(60):
        degrees = []
        total = 0
        for _i in range(20000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            d = (state // 65536) % 1000
            total += d
            degrees.append(d)
        if total % 2 != 0:
            degrees[0] += 1
        ans = simple_graph_exists(degrees)
        check = (check * 131
                 + (1 if ans else 0)) \
            % 1000000007
    print(f"60 cases: checksum {check}")


if __name__ == "__main__":
    main()
