# LeetCode #3273 -- Python mirror of damage.kara: the enemies sorted by
# damage per second of Bob's attacks, compared cross-multiplied, then
# each enemy's damage charged for the seconds that pass before it falls.
from functools import cmp_to_key


def min_damage(power, damage, health):
    n = len(damage)
    time = [(h + power - 1) // power for h in health]

    def compare(a, b):
        x = damage[b] * time[a]
        y = damage[a] * time[b]
        return -1 if x < y else (1 if x > y else 0)

    order = sorted(range(n), key=cmp_to_key(compare))
    elapsed = 0
    total = 0
    for i in order:
        elapsed += time[i]
        total += damage[i] * elapsed
    return total


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    answers = [
        min_damage(4, [1, 2, 3, 4], [4, 5, 6, 8]),
        min_damage(1, [1, 1, 1, 1], [1, 2, 3, 4]),
        min_damage(8, [40], [59]),
        min_damage(2, [2, 4, 6], [4, 8, 12]),
        min_damage(10000, [5, 1, 3], [7, 9, 2]),
    ]
    print("[" + ", ".join(str(a) for a in answers) + "]")
    seed = [3273]
    damage = [1 + next_random(seed) % 10000 for _ in range(100000)]
    health = [1 + next_random(seed) % 10000 for _ in range(100000)]
    print(f"{min_damage(1, damage, health)} {min_damage(37, damage, health)} {min_damage(10000, damage, health)}")
    total = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 12
        power = 1 + next_random(seed) % 10
        d = [1 + next_random(seed) % 30 for _ in range(n)]
        h = [1 + next_random(seed) % 30 for _ in range(n)]
        answer = min_damage(power, d, h)
        total += answer
        check = (check * 31 + answer) % 1000000007
    print(f"3000 random fights: damage sum {total}, checksum {check}")


main()
