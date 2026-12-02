# LeetCode #3032: Count Numbers With Unique Digits II -- the Python
# mirror of unique.kara: every number from a to b taken apart digit by
# digit, each digit marked in a bit mask, and the number counted when no
# digit finds its bit already set.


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
    first = number_count(1, 20)
    second = number_count(9, 19)
    third = number_count(80, 120)
    print(f"{first} {second} {third}")
    print(f"{number_count(1, 1000)} {number_count(901, 1000)}")
    seed = 3032

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = 0
    check = 0
    for _ in range(20000):
        top = [10, 100, 1000][nr() % 3]
        x = 1 + nr() % top
        y = 1 + nr() % top
        count = number_count(min(x, y), max(x, y))
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"20000 random ranges: {total} numbers, checksum {check}")


main()
