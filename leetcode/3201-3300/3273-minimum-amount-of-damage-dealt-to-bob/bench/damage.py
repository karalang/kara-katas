# LeetCode #3273 -- the bench, in Python, the same as damage.kara: the enemies sorted by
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


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 100000 enemies, the constraints' most, damage and health from 1 to
    # 10^4, fought with 12 powers from 1 to 10^4, all drawn before any
    # is answered
    seed = [3273]
    damage = [1 + next_random(seed) % 10000 for _ in range(100000)]
    health = [1 + next_random(seed) % 10000 for _ in range(100000)]
    powers = [1, 2, 3, 5, 8, 13, 37, 100, 271, 1000, 4096, 10000]
    total = 0
    check = 0
    for power in powers:
        answer = min_damage(power, damage, health)
        total += answer % 1000000007
        check = (check * 31 + answer) % 1000000007
    print(f"100000 enemies, 12 powers: damage sum mod p {total}, checksum {check}")


main()
