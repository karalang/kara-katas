# LeetCode #3147 -- the ★ arm's mirror: the energy gained starting from
# i is energy[i] plus the energy gained starting from i + k, filled in
# one pass from the end, the largest kept.


def maximum_energy(energy, k):
    n = len(energy)
    gained = [0] * n
    best = None
    for i in range(n - 1, -1, -1):
        gained[i] = energy[i] + (gained[i + k] if i + k < n else 0)
        best = gained[i] if best is None else max(best, gained[i])
    return best



seed = 3147


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    jumps = [1, 2, 7, 64, 317, 1000, 50000, 99999]
    dungeons = []
    for _ in range(8):
        dungeons.append([next_random() % 2001 - 1000 for _ in range(100000)])
    check = 0
    for _ in range(40):
        for d in range(8):
            check = (check * 31 + maximum_energy(dungeons[d], jumps[d]) + 1000) % 1000000007
    print(f"8 dungeons of 100000 energies, 40 rounds: checksum {check}")


main()
