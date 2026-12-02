# LeetCode #2578: Split With Minimum Sum -- the ★ arm's sorted digits
# dealt out in turn, benched; mirrors split.kara.


def split_num(num):
    digits = []
    rest = num
    while rest > 0:
        digits.append(rest % 10)
        rest //= 10
    digits.sort()
    first = second = 0
    for i, d in enumerate(digits):
        if i % 2 == 0:
            first = first * 10 + d
        else:
            second = second * 10 + d
    return first + second


seed = 2578


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    check = 0
    for _ in range(2000000):
        hi = next_random()
        num = (hi * 32768 + next_random()) % 999999991 + 10
        check = (check * 31 + split_num(num)) % 1000000007
    print(f"2000000 numbers to 10^9: checksum {check}")


main()
