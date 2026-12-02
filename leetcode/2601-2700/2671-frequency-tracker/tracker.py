# LeetCode #2671: Frequency Tracker -- the ★ arm in Python: a dict of each
# number's count and a list, grown as counts grow, of how many numbers
# have each count. Prints the same lines as tracker.kara.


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


def answers(ops):
    tracker = FrequencyTracker()
    out = []
    for kind, value in ops:
        if kind == 0:
            tracker.add(value)
        elif kind == 1:
            tracker.delete_one(value)
        else:
            out.append(tracker.has_frequency(value))
    return out


seed = 2671


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show_ops(ops):
    return "[" + ", ".join(f"({k}, {v})" for k, v in ops) + "]"


def show_bools(bs):
    return "[" + ", ".join("true" if b else "false" for b in bs) + "]"


def main():
    fixed = [
        [(0, 3), (0, 3), (2, 2)],
        [(0, 1), (1, 1), (2, 1)],
        [(2, 2), (0, 3), (2, 1)],
        [(1, 7), (2, 1), (0, 7), (1, 8), (2, 1)],
        [(0, 4), (0, 4), (2, 2), (0, 4), (2, 2), (2, 3)],
        [(0, 1), (0, 2), (2, 1), (1, 1), (2, 1), (1, 2), (2, 1), (2, 2)],
    ]
    for ops in fixed:
        print(f"{show_ops(ops)} -> {show_bools(answers(ops))}")
    for count, most in [(2000, 20), (3, 2000)]:
        yes = check = 0
        for _ in range(count):
            n = most if count == 3 else next_random() % most + 1
            if count == 3:
                pool = []
                for _ in range(60):
                    a = next_random()
                    b = next_random()
                    pool.append((a * 32768 + b) % 100000 + 1)
            else:
                pool = [1, 2, 3, 4, 5]
            top = 60 if count == 3 else 4
            ops = []
            for _ in range(n):
                kind = next_random() % 3
                if kind == 2:
                    ops.append((2, next_random() % top + 1))
                else:
                    ops.append((kind, pool[next_random() % len(pool)]))
            for a in answers(ops):
                if a:
                    yes += 1
                check = (check * 1009 + (2 if a else 1)) % 1000000007
        print(f"{count} runs of up to {most} operations: {yes} true, checksum {check}")


main()
