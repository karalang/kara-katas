# LeetCode #3200 -- the rows arm in Python, mirrored line for line.


def build(first, second):
    have = [first, second]
    row = 1
    while have[(row - 1) % 2] >= row:
        have[(row - 1) % 2] -= row
        row += 1
    return row - 1


def max_height_of_triangle(red, blue):
    return max(build(red, blue), build(blue, red))


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    cases = [(2, 4), (2, 1), (1, 1), (10, 1), (100, 100), (1, 100)]
    print("[" + ", ".join(str(max_height_of_triangle(r, b)) for r, b in cases) + "]")
    by_height = [0] * 20
    total = 0
    for red in range(1, 101):
        for blue in range(1, 101):
            h = max_height_of_triangle(red, blue)
            by_height[h] += 1
            total += h
    print(f"10000 pairs: height sum {total}, by height [{', '.join(map(str, by_height))}]")
    seed = [3200]
    check = 0
    for _ in range(3000):
        red = 1 + next_random(seed) % 100
        blue = 1 + next_random(seed) % 100
        check = (check * 31 + max_height_of_triangle(red, blue)) % 1000000007
    print(f"3000 random pairs: checksum {check}")


main()
