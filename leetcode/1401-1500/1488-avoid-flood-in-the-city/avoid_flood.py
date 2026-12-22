#!/usr/bin/env python3
# LeetCode #1488: Avoid Flood in The City -- Python mirror of the
# star arm: dry days in a sorted list (bisect), each lake's last
# rain in a dict; on a repeat rain claim the smallest dry day after
# that lake's last rain and before it, else flood. Unused dry days
# dry lake 1.
import bisect


def avoid_flood(rains):
    ans = []
    dry = []
    for i, lake in enumerate(rains):
        if lake == 0:
            dry.append(i)
            ans.append(1)
        else:
            ans.append(-1)
    last = {}
    for i, lake in enumerate(rains):
        if lake > 0:
            prev = last.get(lake, -1)
            if prev >= 0:
                at = bisect.bisect_right(dry, prev)
                if at == len(dry) or dry[at] >= i:
                    return []
                ans[dry.pop(at)] = lake
            last[lake] = i
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def show(ans):
    return "[" + ",".join(map(str, ans)) + "]"


def fold(ans, check):
    check = (check * 131 + len(ans) + 2) % 1000000007
    for x in ans:
        check = (check * 131 + x + 2) % 1000000007
    return check


def main():
    shown = [
        show(avoid_flood([1, 2, 3, 4])),
        show(avoid_flood([1, 2, 0, 0, 2, 1])),
        show(avoid_flood([1, 2, 0, 1, 2])),
        show(avoid_flood([69, 0, 0, 0, 69])),
        show(avoid_flood([0, 0])),
        show(avoid_flood([1, 0, 1])),
        show(avoid_flood([1, 1])),
    ]
    print(" | ".join(shown))
    seed = 1488
    rains = []
    for _ in range(50000):
        seed, r = next_random(seed)
        rains.append(1 + r % 1000)
        rains.append(0)
    print(f"100000 days: checksum {fold(avoid_flood(rains), 0)}")
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 16
        case = []
        for _ in range(n):
            seed, r = next_random(seed)
            case.append(r % 5)
        check = fold(avoid_flood(case), check)
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
