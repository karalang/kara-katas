# Mirror of damage.kara's bench (the ★ arm).


def maximum_total_damage(power):
    damage = []
    total = []
    for p in sorted(power):
        if damage and damage[-1] == p:
            total[-1] += p
        else:
            damage.append(p)
            total.append(p)
    m = len(damage)
    best = [0] * (m + 1)
    j = 0
    for i in range(m):
        while damage[j] < damage[i] - 2:
            j += 1
        best[i + 1] = max(best[i], best[j] + total[i])
    return best[m]


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    seed = [3186]
    arrays = []
    for t in range(12):
        top = 1000000000 if t % 2 == 0 else 100000
        power = []
        for _ in range(100000):
            r = next_random(seed) * 32768
            r += next_random(seed)
            power.append(1 + r % top)
        arrays.append(power)
    total = 0
    check = 0
    for _ in range(8):
        for power in arrays:
            damage = maximum_total_damage(power)
            total += damage
            check = (check * 31 + damage) % 1000000007
    print(f"12 arrays of 100000 spells, 8 rounds: damage sum {total}, checksum {check}")


main()
