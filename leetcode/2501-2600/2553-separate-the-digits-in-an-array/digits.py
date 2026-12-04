# LeetCode #2553: Separate the Digits in an Array -- Python mirror of the
# ★ arm (digits.kara): each number's digits come off the right with % 10
# and // 10, gathered in reverse and appended back to front.


def separate_digits(nums):
    out = []
    part = []
    for n in nums:
        part.clear()
        m = n
        while m > 0:
            part.append(m % 10)
            m //= 10
        for i in range(len(part) - 1, -1, -1):
            out.append(part[i])
    return out


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def wide_random(seed):
    return next_random(seed) * 32768 + next_random(seed)


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [
        [13, 25, 83, 77],
        [7, 1, 3, 9],
        [100000],
        [10, 1, 100, 1000],
        [90909, 1, 99999],
        [5],
    ]
    for nums in fixed:
        print(f"{show(nums)} -> {show(separate_digits(nums))}")
    seed = [2553]
    for count, most, top in [(2000, 8, 100), (20, 1000, 100000)]:
        digits = 0
        total = 0
        check = 0
        for _ in range(count):
            n = next_random(seed) % most + 1
            nums = [wide_random(seed) % top + 1 for _ in range(n)]
            answer = separate_digits(nums)
            assert answer == [int(c) for x in nums for c in str(x)]
            digits += len(answer)
            for d in answer:
                total += d
                check = (check * 11 + d) % 1000000007
        print(f"{count} arrays of up to {most} numbers: {digits} digits, sum {total}, checksum {check}")


main()
