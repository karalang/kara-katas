# LeetCode #3094 bench -- the ★ arm's mirror: the zeros counted with 0,
# each bit asked once and again to flip n back.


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


def main():
    count = 30000
    seed = 3094

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    hidden = [(nr() << 15 | nr()) % (1 << 30) for _ in range(count)]
    check = 0
    for n in hidden:
        check = (check * 31 + find_number(Api(n))) % 1000000007
    print(f"{count} hidden numbers: checksum {check}")


main()
