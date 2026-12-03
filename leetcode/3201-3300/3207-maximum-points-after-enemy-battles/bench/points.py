# Mirror of points.kara (the ★ arm) and its bench.


def maximum_points(enemy_energies, current_energy):
    weakest = min(enemy_energies)
    if current_energy < weakest:
        return 0
    total = sum(enemy_energies)
    return (current_energy + total - weakest) // weakest


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    seed = [3207]
    cases = []
    for _ in range(20):
        enemies = [1 + (next_random(seed) * 32768 + next_random(seed)) % 1000000000 for _ in range(100000)]
        energy = (next_random(seed) * 32768 + next_random(seed)) % 1000000001
        cases.append((enemies, energy))
    total = 0
    check = 0
    for _ in range(100):
        for enemies, energy in cases:
            points = maximum_points(enemies, energy)
            total += points
            check = (check * 31 + points) % 1000000007
    print(f"20 cases of 100000 enemies, 100 rounds: point sum {total}, checksum {check}")


main()
