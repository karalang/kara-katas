# LeetCode #3047 -- the ★ arm's mirror: every pair of rectangles
# overlapped, the widest square side over all pairs, squared.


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


def random_rectangles(n, span):
    bottom_left = []
    top_right = []
    for _ in range(n):
        a = 1 + nr() % span
        b = 1 + nr() % span
        c = a + 1 + nr() % span
        d = b + 1 + nr() % span
        bottom_left.append([a, b])
        top_right.append([c, d])
    return bottom_left, top_right


def main():
    ex1 = largest_square_area([[1, 1], [2, 2], [3, 1]], [[3, 3], [4, 4], [6, 6]])
    ex2 = largest_square_area([[1, 1], [2, 2], [1, 2]], [[3, 3], [4, 4], [3, 4]])
    ex3 = largest_square_area([[1, 1], [3, 3], [3, 1]], [[2, 2], [4, 4], [4, 2]])
    print(f"{ex1} {ex2} {ex3}")
    bl, tr = random_rectangles(1000, 5000000)
    nested_bl = [[1 + i * 5000, 1 + i * 5000] for i in range(1000)]
    nested_tr = [[10000000 - i * 5000, 10000000 - i * 5000] for i in range(1000)]
    print(f"{largest_square_area(bl, tr)} {largest_square_area(nested_bl, nested_tr)}")
    total = 0
    check = 0
    for _ in range(5000):
        n = 2 + nr() % 29
        span = [5, 50, 1000000][nr() % 3]
        bl, tr = random_rectangles(n, span)
        area = largest_square_area(bl, tr)
        total += area
        check = (check * 31 + area) % 1000000007
    print(f"5000 random sets: area sum {total}, checksum {check}")


main()
