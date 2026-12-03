# LeetCode #3259 -- two running bests, ending with drink A this hour and
# with drink B, carried with the hour before so that a switch can give up
# one hour. The bench, in Python.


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
    # n drinks of energy 1 to high; a value is drawn from two random
    # numbers, since one reaches only 32767
    drinks = []
    for _ in range(n):
        x = next_random()
        y = next_random()
        drinks.append(1 + (x * 32768 + y) % high)
    return drinks


def main():
    # 36 pairs of 100000 hours, the constraints' most, energy 1 to
    # 100000, all drawn before any is answered
    cases = [(random_drinks(100000, 100000), random_drinks(100000, 100000)) for _ in range(36)]
    total = check = 0
    for a, b in cases:
        best = max_energy_boost(a, b)
        total += best
        check = (check * 31 + best) % 1000000007
    print(f"36 pairs of 100000 hours: energy sum {total}, checksum {check}")


main()
