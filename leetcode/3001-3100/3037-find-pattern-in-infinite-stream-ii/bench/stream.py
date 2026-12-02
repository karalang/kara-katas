# LeetCode #3037: Find Pattern in Infinite Stream II -- the bench twin of
# stream.kara: KMP on the bits as they come, the failure table built
# first and each bit read once.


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


def main():
    count, rounds = 200, 15
    seed = 3037

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    streams = []
    patterns = []
    for _ in range(count):
        n = 20000 + nr() % 20000
        bits = [1 if nr() % 8 < 7 else 0 for _ in range(n)]
        length = 1000 + nr() % 9001
        frm = nr() % n
        patterns.append([bits[(frm + i) % n] for i in range(length)])
        streams.append(InfiniteStream(bits))
    check = 0
    for rnd in range(rounds):
        for i in range(count):
            streams[i].at = 0
            check = (check * 31 + find_pattern(streams[i], patterns[i]) + rnd) % 1000000007
    print(f"{count} streams of 20000 to 39999 bits, {rounds} rounds: checksum {check}")


main()
