# LeetCode #3125 -- the ★ arm's mirror: the largest x is the highest power
# of two in n, less one.


def max_number(n):
    top = 1 << (n.bit_length() - 1)
    return top - 1


seed = 3125


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count = 2000000
    numbers = []
    for _ in range(count):
        wide = (next_random() << 45) + (next_random() << 30) + (next_random() << 15) + next_random()
        numbers.append(1 + (wide >> (next_random() % 60)))
    check = 0
    for _ in range(5):
        for n in numbers:
            check = (check * 31 + max_number(n) % 1000000007) % 1000000007
    print(f"{count} numbers, 5 rounds: checksum {check}")


main()
