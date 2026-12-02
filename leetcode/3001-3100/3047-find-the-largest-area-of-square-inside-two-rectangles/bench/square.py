# LeetCode #3047 -- the bench twin of square.py.


def largest_square_area(bottom_left, top_right):
    n = len(bottom_left)
    side = 0
    for i in range(n):
        for j in range(i + 1, n):
            width = min(top_right[i][0], top_right[j][0]) - max(bottom_left[i][0], bottom_left[j][0])
            height = min(top_right[i][1], top_right[j][1]) - max(bottom_left[i][1], bottom_left[j][1])
            side = max(side, min(width, height))
    return side * side


seed = 3047


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, size, rounds = 10, 1000, 3
    cases = []
    for _ in range(count):
        bottom_left = []
        top_right = []
        for _ in range(size):
            a = 1 + nr() % 5000
            b = 1 + nr() % 5000
            c = a + 1 + nr() % 5000
            d = b + 1 + nr() % 5000
            bottom_left.append([a, b])
            top_right.append([c, d])
        cases.append((bottom_left, top_right))
    check = 0
    for rnd in range(rounds):
        for bottom_left, top_right in cases:
            check = (check * 31 + largest_square_area(bottom_left, top_right) % 1000000007 + rnd) % 1000000007
    print(f"{count} sets of {size} rectangles, {rounds} rounds: checksum {check}")


main()
