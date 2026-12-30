# LeetCode #3680: Generate Schedule -- the
# star arm mirrored in Python. The circle
# method splits the unordered pairs into
# matching rounds (a dummy bye team joins
# when n is odd); each round is emitted with
# a match disjoint from the previous day
# first, once as listed and once with every
# match reversed, with a fixed round order
# for the tight n = 5 case. n <= 4 answers
# empty. The harness folds validity and
# length only, never schedule identity, and
# the output is byte-identical to the Kara
# arms.
#


MOD = 1000000007


def generate_schedule(n):
    if n <= 4:
        return []
    big_n = n if n % 2 == 0 else n + 1
    rounds = []
    for r in range(big_n - 1):
        round_ = []
        if r < n and big_n - 1 < n:
            round_.append([r, big_n - 1])
        for k in range(1, big_n // 2):
            a = (r + k) % (big_n - 1)
            b = (r - k) % (big_n - 1)
            if a < n and b < n:
                round_.append([a, b])
        rounds.append(round_)
    schedule = []
    for leg in range(2):
        if n == 5 and leg == 0:
            order = [0, 2, 1, 3, 4]
        elif n == 5:
            order = [1, 0, 3, 2, 4]
        else:
            order = range(len(rounds))
        for ri in order:
            matches = [[a, b] if leg == 0
                       else [b, a]
                       for a, b in rounds[ri]]
            start = 0
            if schedule:
                p, q = schedule[-1]
                while (matches[start][0] in (p, q)
                       or matches[start][1]
                       in (p, q)):
                    start += 1
            schedule.append(matches[start])
            for offset, match in enumerate(matches):
                if offset != start:
                    schedule.append(match)
    return schedule


def valid_schedule(n, schedule):
    if n <= 4:
        return 1 if len(schedule) == 0 else 0
    if len(schedule) != n * (n - 1):
        return 0
    seen = bytearray(n * n)
    for i, match in enumerate(schedule):
        if len(match) != 2:
            return 0
        a, b = match
        if (a < 0 or a >= n or b < 0 or b >= n
                or a == b or seen[a * n + b]):
            return 0
        seen[a * n + b] = 1
        if i > 0:
            p, q = schedule[i - 1]
            if a in (p, q) or b in (p, q):
                return 0
    return 1


def encode(n, schedule):
    return (valid_schedule(n, schedule) * 10000
            + len(schedule))


def fold(check, code):
    return (check * 131 + code) % MOD


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    cases = [3, 5, 2, 4, 6, 7, 8, 9, 10]
    shown = []
    for n in cases:
        schedule = generate_schedule(n)
        shown.append(
            f"{valid_schedule(n, schedule)}"
            f":{len(schedule)}")
    print(" ".join(shown))
    big = 0
    for t in range(200):
        n = 2 + t % 9
        big = fold(big,
                   encode(n, generate_schedule(n)))
    print(f"big case: checksum {big}")
    rng = Lcg(3680)
    check = 0
    for _ in range(1000):
        n = 2 + rng.next() % 9
        check = fold(
            check, encode(n, generate_schedule(n)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
