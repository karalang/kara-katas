# Mirror of damage.kara (the ★ arm) and its harness.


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
    examples = [
        [1, 1, 3, 4],
        [7, 1, 6, 6],
        [5],
        [1, 2, 3, 4, 5],
        [1000000000, 1000000000, 1000000000],
    ]
    answers = [maximum_total_damage(power) for power in examples]
    print("[" + ", ".join(str(a) for a in answers) + "]")
    seed = [3186]
    big = []
    for top in [1000000000, 100000, 10]:
        power = []
        for _ in range(100000):
            r = next_random(seed) * 32768
            r += next_random(seed)
            power.append(1 + r % top)
        big.append(maximum_total_damage(power))
    print("[" + ", ".join(str(b) for b in big) + "]")
    total = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 12
        power = [1 + next_random(seed) % 15 for _ in range(n)]
        damage = maximum_total_damage(power)
        total += damage
        check = (check * 31 + damage) % 1000000007
    print(f"3000 random arrays: damage sum {total}, checksum {check}")


main()
