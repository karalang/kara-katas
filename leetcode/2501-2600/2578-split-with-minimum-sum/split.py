# LeetCode #2578: Split With Minimum Sum -- the ★ arm's sorted digits
# dealt out in turn, mirrored; prints what split.kara prints.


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
    for num in [4325, 687, 10, 1000000000, 999999999, 112233, 90807]:
        print(f"{num} -> {split_num(num)}")
    for few in [False, True]:
        total = check = 0
        for _ in range(2000):
            num = 0
            if few:
                digits = next_random() % 8 + 2
                num = [1, 9][next_random() % 2]
                for _ in range(1, digits):
                    num = num * 10 + [0, 1, 9][next_random() % 3]
            else:
                while num < 10:
                    hi = next_random()
                    num = (hi * 32768 + next_random()) % 1000000000 + 1
                    num //= [1, 10, 1000, 100000][next_random() % 4]
            s = split_num(num)
            total += s
            check = (check * 31 + s) % 1000000007
        kind = "of 0, 1 and 9" if few else "to 10^9"
        print(f"2000 numbers {kind}: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
