# LeetCode #3094 -- the ★ arm's mirror: the zeros counted by a question
# with 0, then each single bit asked, compared with that count, and asked
# again to flip n back.


class Api:
    def __init__(self, n):
        self.n = n

    def common_bits(self, num):
        same = sum(1 for i in range(30) if (self.n >> i) & 1 == (num >> i) & 1)
        self.n ^= num
        return same


def find_number(api):
    zeros = api.common_bits(0)
    n = 0
    for i in range(30):
        if api.common_bits(1 << i) > zeros:
            n |= 1 << i
        api.common_bits(1 << i)
    return n


def found(n):
    return find_number(Api(n))


def main():
    print(f"{found(31)} {found(33)}")
    print(f"{found(0)} {found((1 << 30) - 1)}")
    seed = 3094

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    right = 0
    check = 0
    for _ in range(20000):
        n = (nr() << 15 | nr()) % (1 << 30)
        got = found(n)
        if got == n:
            right += 1
        check = (check * 31 + got) % 1000000007
    print(f"20000 random numbers: {right} found, checksum {check}")


main()
