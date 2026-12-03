# LeetCode #3259 -- Python mirror of the starred arm: two running bests,
# ending with drink A this hour and with drink B, carried with the hour
# before so that a switch can give up one hour.


def max_energy_boost(a, b):
    a2 = b2 = a1 = b1 = 0
    for i in range(len(a)):
        with_a = max(a1, b2) + a[i]
        with_b = max(b1, a2) + b[i]
        a2, b2 = a1, b1
        a1, b1 = with_a, with_b
    return max(a1, b1)


seed = 3259


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_drinks(n, high):
    drinks = []
    for _ in range(n):
        x = next_random()
        y = next_random()
        drinks.append(1 + (x * 32768 + y) % high)
    return drinks


def main():
    cases = [
        ([1, 3, 1], [3, 1, 1]),
        ([4, 1, 1], [1, 1, 3]),
        ([2, 2, 2], [2, 2, 2]),
        ([9, 1, 1, 1, 1], [1, 1, 1, 1, 9]),
        ([9, 1, 1, 9, 9, 1, 1, 9], [1, 9, 9, 1, 1, 9, 9, 1]),
    ]
    print("[" + ", ".join(str(max_energy_boost(a, b)) for a, b in cases) + "]")
    n = 100000
    a = random_drinks(n, 100000)
    b = random_drinks(n, 100000)
    blocks_a = [100000 if (i // 1000) % 2 == 0 else 1 for i in range(n)]
    blocks_b = [1 if (i // 1000) % 2 == 0 else 100000 for i in range(n)]
    ones = [1] * n
    twos = [2] * n
    print(f"[{max_energy_boost(a, b)}, {max_energy_boost(blocks_a, blocks_b)}, {max_energy_boost(ones, twos)}]")
    total = check = 0
    for _ in range(3000):
        hours = 3 + next_random() % 38
        a = random_drinks(hours, 20)
        b = random_drinks(hours, 20)
        best = max_energy_boost(a, b)
        total += best
        check = (check * 31 + best) % 1000000007
    print(f"3000 random pairs: energy sum {total}, checksum {check}")


main()
