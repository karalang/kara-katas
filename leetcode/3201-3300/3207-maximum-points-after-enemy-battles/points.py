# LeetCode #3207 -- the formula arm in Python, mirrored line for line.


def maximum_points(enemy_energies, current_energy):
    weakest = min(enemy_energies)
    if current_energy < weakest:
        return 0
    total = sum(enemy_energies)
    return (current_energy + total - weakest) // weakest


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw(top, seed):
    return (next_random(seed) * 32768 + next_random(seed)) % top


def main():
    cases = [([3, 2, 2], 2), ([2], 10), ([5, 7, 9], 4), ([5, 7, 9], 5), ([1], 0)]
    print("[" + ", ".join(str(maximum_points(e, c)) for e, c in cases) + "]")
    seed = [3207]
    strong = [1000000000] * 100000
    drawn = [1 + draw(1000000000, seed) for _ in range(100000)]
    one_weak = [500000000 + draw(500000001, seed) for _ in range(100000)]
    one_weak[50000] = 1
    print(f"[{maximum_points(strong, 1000000000)}, {maximum_points(drawn, 1000000000)}, {maximum_points(one_weak, 1)}]")
    total = 0
    check = 0
    for t in range(3000):
        n = 1 + next_random(seed) % 40
        top = 1000000000 if t % 2 == 0 else 9
        enemies = [1 + draw(top, seed) for _ in range(n)]
        energy = draw(top + 1, seed)
        points = maximum_points(enemies, energy)
        total += points
        check = (check * 31 + points) % 1000000007
    print(f"3000 random cases: point sum {total}, checksum {check}")


main()
