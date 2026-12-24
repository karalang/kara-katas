#!/usr/bin/env python3
# LeetCode #3437: Permutations III -- Python mirror
# of the star arm: backtracking that only ever tries
# the parity class the next position requires, values
# in increasing order, so complete permutations come
# out in lexicographic order with no sort.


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


def show_one(perm):
    return ",".join(str(x) for x in perm)


def show(ans):
    return ";".join(show_one(v) for v in ans)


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
    shown = [show(permute(n)) for n in (4, 2, 3, 1, 5)]
    print(" | ".join(shown))
    # the big case: n = 10, the constraint maximum;
    # 2 * 5! * 5! = 28800 permutations.
    big_ans = permute(10)
    print(
        f"big case: {len(big_ans)} permutations, "
        f"first {show_one(big_ans[0])}, last {show_one(big_ans[-1])}"
    )
    # 2000 random cases: n in 1..7.
    seed = 3437
    check = 0
    for _case in range(2000):
        seed, r = next_random(seed)
        check = fold_ans(check, permute(1 + r % 7))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
