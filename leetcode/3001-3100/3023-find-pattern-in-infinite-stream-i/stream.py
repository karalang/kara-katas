# LeetCode #3023 -- the ★ arm's mirror: KMP on the bits as they come,
# the stream the bits given repeated without end.


class InfiniteStream:
    def __init__(self, bits):
        self.bits = bits
        self.at = 0

    def next(self):
        bit = self.bits[self.at % len(self.bits)]
        self.at += 1
        return bit


def find_pattern(stream, pattern):
    m = len(pattern)
    fail = [0] * m
    k = 0
    for i in range(1, m):
        while k > 0 and pattern[i] != pattern[k]:
            k = fail[k - 1]
        if pattern[i] == pattern[k]:
            k += 1
        fail[i] = k
    matched = 0
    read = 0
    while True:
        bit = stream.next()
        read += 1
        while matched > 0 and bit != pattern[matched]:
            matched = fail[matched - 1]
        if bit == pattern[matched]:
            matched += 1
        if matched == m:
            return read - m


def find_in(bits, pattern):
    return find_pattern(InfiniteStream(list(bits)), pattern)


def main():
    first = find_in([1, 1, 1, 0, 1, 1, 1], [0, 1])
    second = find_in([0, 0, 0, 0], [0])
    third = find_in([1, 0, 1, 1, 0, 1, 1, 0, 1], [1, 1, 0, 1])
    print(f"{first} {second} {third}")
    long_bits = [0 if i % 99 == 98 else 1 for i in range(99792)] + [1] * 99 + [0]
    pattern = [0 if i == 99 else 1 for i in range(100)]
    print(f"{find_in(long_bits, pattern)}")
    seed = 3023

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + nr() % 60
        ones = 1 + nr() % 3
        bits = [1 if nr() % 4 < ones else 0 for _ in range(n)]
        length = 1 + nr() % 12
        frm = nr() % n
        pattern = [bits[(frm + i) % n] for i in range(length)]
        at = find_in(bits, pattern)
        total += at
        check = (check * 31 + at) % 1000000007
    print(f"20000 random streams: index sum {total}, checksum {check}")


main()
