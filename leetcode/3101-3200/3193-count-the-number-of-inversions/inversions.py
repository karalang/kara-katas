# Mirror of inversions.kara (the ★ arm) and its harness.

MOD = 1000000007


def number_of_permutations(n, requirements):
    need = [-1] * n
    for r in requirements:
        need[r[0]] = r[1]
    top = max(r[1] for r in requirements)
    ways = [0] * (top + 1)
    ways[0] = 0 if need[0] > 0 else 1
    for i in range(1, n):
        prefix = [0] * (top + 2)
        for j in range(top + 1):
            prefix[j + 1] = (prefix[j] + ways[j]) % MOD
        for j in range(top + 1):
            low = max(j - i, 0)
            ways[j] = (prefix[j + 1] - prefix[low] + MOD) % MOD
        if need[i] >= 0:
            for j in range(top + 1):
                if j != need[i]:
                    ways[j] = 0
    return ways[need[n - 1]]


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


# requirements read off a permutation of 0 .. n - 1 made by `swaps`
# random swaps of neighbours, so every prefix has at most `swaps`
# inversions: a random set of prefix ends, always with n - 1; when
# `spoil` is set one count is raised by 1, which can make it unmeetable
def draw(n, swaps, spoil, seed):
    perm = list(range(n))
    for _ in range(swaps):
        i = next_random(seed) % (n - 1)
        perm[i], perm[i + 1] = perm[i + 1], perm[i]
    requirements = []
    inversions = 0
    for end in range(n):
        inversions += sum(1 for k in range(end) if perm[k] > perm[end])
        if end == n - 1 or next_random(seed) % 3 == 0:
            requirements.append([end, inversions])
    if spoil:
        at = next_random(seed) % len(requirements)
        requirements[at][1] += 1
    return requirements


def main():
    examples = [
        (3, [[2, 2], [0, 0]]),
        (3, [[2, 2], [1, 1], [0, 0]]),
        (2, [[0, 0], [1, 0]]),
        (2, [[1, 1]]),
        (300, [[299, 400]]),
    ]
    print("[" + ", ".join(str(number_of_permutations(n, r)) for n, r in examples) + "]")
    seed = [3193]
    big = []
    for t in range(6):
        requirements = draw(300, 400, t % 3 == 2, seed)
        big.append(number_of_permutations(300, requirements))
    print("[" + ", ".join(str(b) for b in big) + "]")
    total = 0
    check = 0
    for _ in range(3000):
        n = 2 + next_random(seed) % 7
        swaps = next_random(seed) % 10
        spoil = next_random(seed) % 4 == 0
        ways = number_of_permutations(n, draw(n, swaps, spoil, seed))
        total += ways
        check = (check * 31 + ways) % 1000000007
    print(f"3000 random cases: ways sum {total}, checksum {check}")


main()
