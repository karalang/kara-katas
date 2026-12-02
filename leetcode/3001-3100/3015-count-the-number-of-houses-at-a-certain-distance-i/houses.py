# LeetCode #3015 -- the ★ arm's mirror: every pair i < j, the shortest
# way along the street or across the extra street either way, counted
# for both orders.


def count_of_pairs(n, x, y):
    result = [0] * n
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            along = j - i
            across = abs(x - i) + 1 + abs(y - j)
            back = abs(y - i) + 1 + abs(x - j)
            d = min(along, across, back)
            result[d - 1] += 2
    return result


def show(v):
    return "[" + ", ".join(str(c) for c in v) + "]"


def main():
    first = count_of_pairs(3, 1, 3)
    second = count_of_pairs(5, 2, 4)
    third = count_of_pairs(4, 1, 1)
    print(f"{show(first)} {show(second)} {show(third)}")
    ring = count_of_pairs(100, 1, 100)
    line = count_of_pairs(100, 50, 50)
    print(f"{show(ring[:4])} {sum(ring)} {show(line[:4])} {sum(line)}")
    seed = 3015
    pairs = 0
    check = 0

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    for _ in range(2000):
        n = 2 + nr() % 39
        x = 1 + nr() % n
        y = 1 + nr() % n
        for count in count_of_pairs(n, x, y):
            pairs += count
            check = (check * 31 + count) % 1000000007
    print(f"2000 random streets: {pairs} pairs, checksum {check}")


main()
