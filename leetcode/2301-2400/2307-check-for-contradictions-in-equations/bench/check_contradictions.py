#!/usr/bin/env python3
# LeetCode #2307 bench -- Python: the star arm (weighted
# union-find over a dict of variable ids, weight[x] =
# x / parent[x], path compression in find) on 20000 random cases
# from the LCG: 2..9 variables, 0..15 equations, values from
# powers of two.


def check_contradictions(equations, values):
    ids = {}
    parent = []
    weight = []

    def find(x):
        path = []
        cur = x
        while parent[cur] != cur:
            path.append(cur)
            cur = parent[cur]
        root = cur
        total = 1.0
        for node in path:
            total *= weight[node]
        prefix = 1.0
        for node in path:
            w = weight[node]
            weight[node] = total / prefix
            prefix *= w
            parent[node] = root
        return root, total

    for (a_name, b_name), v in zip(equations, values):
        for name in (a_name, b_name):
            if name not in ids:
                ids[name] = len(parent)
                parent.append(len(parent))
                weight.append(1.0)
        root_a, pot_a = find(ids[a_name])
        root_b, pot_b = find(ids[b_name])
        if root_a == root_b:
            if abs((pot_a / pot_b) / v - 1.0) > 0.00001:
                return True
        else:
            parent[root_a] = root_b
            weight[root_a] = v * pot_b / pot_a
    return False


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    table = [0.25, 0.5, 1.0, 2.0, 4.0]
    seed = 2307
    check = 0
    for _ in range(20000):
        seed, r = next_random(seed)
        n = 2 + r % 8
        seed, r = next_random(seed)
        m = r % 16
        equations = []
        values = []
        for _ in range(m):
            seed, r = next_random(seed)
            a = r % n
            seed, r = next_random(seed)
            b = r % n
            equations.append((f"v{a}", f"v{b}"))
            seed, r = next_random(seed)
            values.append(table[r % 5])
        got = int(check_contradictions(equations, values))
        check = (check * 131 + got) % 1000000007
    print(f"20000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
