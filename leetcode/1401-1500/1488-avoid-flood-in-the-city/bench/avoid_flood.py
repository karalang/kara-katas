#!/usr/bin/env python3
# LeetCode #1488 bench -- Python: the star arm (greedy claim of the
# smallest dry day after the last rain) on 20 rounds of 100000
# days: 50000 rain/dry pairs, lakes 1..10000 from the LCG. The
# ordered dry-day set is a disjoint-set "next free dry day" list.


def avoid_flood(rains):
    n = len(rains)
    ans = [1 if lake == 0 else -1 for lake in rains]
    parent = [i if rains[i] == 0 else i + 1 for i in range(n)] + [n]

    def find_next(x):
        root = x
        while parent[root] != root:
            root = parent[root]
        while parent[x] != root:
            parent[x], x = root, parent[x]
        return root

    last = {}
    for i, lake in enumerate(rains):
        if lake > 0:
            prev = last.get(lake, -1)
            if prev >= 0:
                d = find_next(prev + 1)
                if d >= i:
                    return []
                ans[d] = lake
                parent[d] = find_next(d + 1)
            last[lake] = i
    return ans


def main():
    seed = 1488
    check = 0
    for _ in range(20):
        rains = []
        for _ in range(50000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            rains.append(1 + (seed // 65536) % 10000)
            rains.append(0)
        ans = avoid_flood(rains)
        check = (check * 131 + len(ans) + 2) % 1000000007
        for x in ans:
            check = (check * 131 + x + 2) % 1000000007
    print(f"20 rounds of 100000 days: checksum {check}")


if __name__ == "__main__":
    main()
