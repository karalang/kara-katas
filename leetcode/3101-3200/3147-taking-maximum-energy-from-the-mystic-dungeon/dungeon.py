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
    first = maximum_energy([5, 2, -10, -5, 1], 3)
    second = maximum_energy([-2, -3, -1], 2)
    print(f"{first} {second}")
    wide = [next_random() % 2001 - 1000 for _ in range(100000)]
    print(f"100000 energies: {maximum_energy(wide, 1)} {maximum_energy(wide, 317)} {maximum_energy(wide, 99999)}")
    check = 0
    total = 0
    for _ in range(3000):
        n = 2 + next_random() % 11
        energy = [next_random() % 21 - 10 for _ in range(n)]
        k = 1 + next_random() % (n - 1)
        got = maximum_energy(energy, k)
        total += got
        check = (check * 31 + got + 1000) % 1000000007
    print(f"3000 random dungeons: energy sum {total}, checksum {check}")


main()
