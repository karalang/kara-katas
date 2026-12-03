# Mirror of height.kara (the ★ arm) and its bench.


def build(first, second):
    have = [first, second]
    row = 1
    while have[(row - 1) % 2] >= row:
        have[(row - 1) % 2] -= row
        row += 1
    return row - 1


def max_height_of_triangle(red, blue):
    return max(build(red, blue), build(blue, red))


def main():
    total = 0
    check = 0
    for _ in range(2):
        for red in range(1, 651):
            for blue in range(1, 651):
                h = max_height_of_triangle(red, blue)
                total += h
                check = (check * 31 + h) % 1000000007
    print(f"every pair of 1 to 650 balls, 2 rounds: height sum {total}, checksum {check}")


main()
