# LeetCode #2553: Separate the Digits in an Array -- the ★ arm in Python,
# benched: each number's digits come off the right with % 10 and // 10,
# gathered in reverse and appended back to front, the same workload as
# digits.kara.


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


seed = 2553


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def place(n):
    a = next_random()
    b = next_random()
    return (a * 32768 + b) % n


def main():
    # 100000 numbers to 10^5 built once; then 300 passes, each changing
    # 1000 numbers and asking, 100 digits of every answer at places the
    # generator picks, its length and the pass folded into the checksum
    n = 100000
    nums = [place(100000) + 1 for _ in range(n)]
    check = 0
    for p in range(300):
        for _ in range(1000):
            k = place(n)
            nums[k] = place(100000) + 1
        answer = separate_digits(nums)
        length = len(answer)
        for _ in range(100):
            check = (check * 11 + answer[place(length)]) % 1000000007
        check = (check + length + p) % 1000000007
    print(f"300 passes over {n} numbers: checksum {check}")


main()
