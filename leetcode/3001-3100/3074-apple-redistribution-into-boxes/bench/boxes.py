# LeetCode #3074 bench -- the ★ arm: the capacities sorted largest
# first and taken until they hold every apple.


def minimum_boxes(apple, capacity):
    left = sum(apple)
    boxes = sorted(capacity, reverse=True)
    used = 0
    for c in boxes:
        if left <= 0:
            break
        left -= c
        used += 1
    return used


def main():
    count, size, rounds = 40, 100000, 8
    seed = 3074

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for _ in range(count):
        apple = [1 + nr() % 1000 for _ in range(size)]
        capacity = [1 + (nr() * 32768 + nr()) % 1000000 for _ in range(size)]
        cases.append((apple, capacity))
    check = 0
    for rnd in range(rounds):
        for apple, capacity in cases:
            check = (check * 31 + minimum_boxes(apple, capacity) + rnd) % 1000000007
    print(f"{count} cases of {size} packs and boxes, {rounds} rounds: checksum {check}")


main()
