#!/usr/bin/env python3
# LeetCode #3437 bench -- Python: the star arm
# (backtracking over the parity class each position
# requires) on 300 queries from the LCG, n in 8..10.
# The checksum folds in the permutation count and
# every entry of every permutation. Generation is
# inside the timed region.


def permute(n):
    results = []
    path = []

    def dfs(used):
        if len(path) == n:
            results.append(list(path))
            return
        need = 2 if not path else 1 - path[-1] % 2
        for v in range(1, n + 1):
            if used >> v & 1:
                continue
            if need != 2 and v % 2 != need:
                continue
            path.append(v)
            dfs(used | (1 << v))
            path.pop()

    dfs(0)
    return results


def fold_ans(check, ans):
    check = (check * 131 + len(ans)) % 1000000007
    for v in ans:
        for x in v:
            check = (check * 131 + x) % 1000000007
    return check


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3437
    check = 0
    for _q in range(300):
        seed, r = next_random(seed)
        check = fold_ans(check, permute(8 + r % 3))
    print(f"300 queries: checksum {check}")


if __name__ == "__main__":
    main()
