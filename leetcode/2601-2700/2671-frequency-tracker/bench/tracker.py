# LeetCode #2671: Frequency Tracker -- the ★ arm in Python, benched: a
# dict of each number's count and a list of how many numbers have each
# count; the same workload as tracker.kara.


class FrequencyTracker:
    def __init__(self):
        self.count = {}
        self.having = [0]

    def add(self, number):
        c = self.count.get(number, 0)
        if c > 0:
            self.having[c] -= 1
        if c + 1 == len(self.having):
            self.having.append(0)
        self.having[c + 1] += 1
        self.count[number] = c + 1

    def delete_one(self, number):
        c = self.count.get(number, 0)
        if c == 0:
            return
        self.having[c] -= 1
        if c > 1:
            self.having[c - 1] += 1
        self.count[number] = c - 1

    def has_frequency(self, frequency):
        return frequency < len(self.having) and self.having[frequency] > 0


seed = 2671


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    pool = []
    for _ in range(50000):
        a = next_random()
        b = next_random()
        pool.append((a * 32768 + b) % 100000 + 1)
    tracker = FrequencyTracker()
    check = 0
    for step in range(10000000):
        kind = next_random() % 4
        if kind == 3:
            f = next_random() % 40 + 1
            answer = 2 if tracker.has_frequency(f) else 1
            check = (check * 1009 + answer + step % 7) % 1000000007
        else:
            a = next_random()
            b = next_random()
            number = pool[(a * 32768 + b) % 50000]
            if kind == 2:
                tracker.delete_one(number)
            else:
                tracker.add(number)
    print(f"10000000 operations on 50000 numbers: checksum {check}")


main()
