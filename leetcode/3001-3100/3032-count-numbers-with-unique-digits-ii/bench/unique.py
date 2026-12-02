# LeetCode #3032: Count Numbers With Unique Digits II -- the bench twin
# of unique.kara: every number from a to b taken apart digit by digit,
# each digit marked in a bit mask, and the number counted when no digit
# finds its bit already set.


def number_count(a, b):
    count = 0
    for x in range(a, b + 1):
        seen = 0
        rest = x
        unique = True
        while rest > 0:
            bit = 1 << (rest % 10)
            if seen & bit:
                unique = False
                break
            seen |= bit
            rest //= 10
        if unique:
            count += 1
    return count


def main():
    count, rounds = 50000, 2
    seed = 3032

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for _ in range(count):
        x = 1 + nr() % 1000
        y = 1 + nr() % 1000
        cases.append((min(x, y), max(x, y)))
    check = 0
    for rnd in range(rounds):
        for a, b in cases:
            check = (check * 31 + number_count(a, b) + rnd) % 1000000007
    print(f"{count} ranges within 1 to 1000, {rounds} rounds: checksum {check}")


main()
