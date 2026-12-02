# LeetCode #1912: Design Movie Rental System --
# the ★ arm in Python: each sorted set is a list
# kept in order with bisect
from bisect import bisect_left, insort


class MovieRentingSystem:
    def __init__(self, n, entries):
        self.unrented = {}
        self.rented = []
        self.price = {}
        for shop, movie, p in entries:
            insort(self.unrented.setdefault(movie, []), (p, shop))
            self.price[(shop, movie)] = p

    def search(self, movie):
        return [c[1] for c in self.unrented.get(movie, [])[:5]]

    def rent(self, shop, movie):
        p = self.price[(shop, movie)]
        copies = self.unrented[movie]
        del copies[bisect_left(copies, (p, shop))]
        insort(self.rented, (p, shop, movie))

    def drop(self, shop, movie):
        p = self.price[(shop, movie)]
        del self.rented[bisect_left(self.rented, (p, shop, movie))]
        insort(self.unrented[movie], (p, shop))

    def report(self):
        return [[r[1], r[2]] for r in self.rented[:5]]


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def run(n, entries, ops):
    sys_ = MovieRentingSystem(n, entries)
    out = []
    for op in ops:
        if op[0] == 0:
            out.append(sys_.search(op[1]))
        elif op[0] == 1:
            sys_.rent(op[1], op[2])
        elif op[0] == 2:
            sys_.drop(op[1], op[2])
        else:
            out.append([x for p in sys_.report() for x in p])
    return out


def drawn_entries(seed, n, movies, count, most_price):
    held = set()
    entries = []
    while len(entries) < count:
        shop = next_random(seed) % n
        movie = 1 + next_random(seed) % movies
        if (shop, movie) not in held:
            held.add((shop, movie))
            entries.append([shop, movie, 1 + next_random(seed) % most_price])
    return entries


def drawn_ops(seed, entries, movies, calls):
    out_now = [False] * len(entries)
    ops = []
    for _ in range(calls):
        kind = next_random(seed) % 5
        if kind < 2:
            ops.append([0, 1 + next_random(seed) % (movies + 1)])
        elif kind == 2:
            ops.append([3])
        else:
            k = next_random(seed) % len(entries)
            op = 2 if out_now[k] else 1
            out_now[k] = not out_now[k]
            ops.append([op, entries[k][0], entries[k][1]])
    return ops


def fold(check, out):
    c = check
    for r in out:
        c = (c * 31 + len(r)) % 1000000007
        for x in r:
            c = (c * 31 + x + 1) % 1000000007
    return c


def show(out):
    return "[" + ", ".join("[" + ", ".join(str(x) for x in r) + "]" for r in out) + "]"


def main():
    entries = [[0, 1, 5], [0, 2, 6], [0, 3, 7], [1, 1, 4], [1, 2, 7], [2, 1, 5]]
    ops = [[0, 1], [1, 0, 1], [1, 1, 2], [3], [2, 1, 2], [0, 2]]
    print(show(run(3, entries, ops)))
    entries = [[0, 7, 3], [1, 7, 1], [2, 7, 3], [3, 7, 2], [0, 8, 5], [1, 8, 5], [6, 9, 4], [5, 9, 4], [4, 9, 6], [3, 9, 1], [2, 9, 9], [1, 9, 4], [0, 9, 8], [5, 11, 6], [5, 10, 6]]
    ops = [[0, 5], [3], [0, 7], [1, 1, 7], [1, 0, 8], [1, 1, 8], [3], [2, 1, 7], [3], [0, 7], [1, 0, 7], [1, 1, 7], [1, 2, 7], [1, 3, 7], [0, 7], [0, 9], [2, 0, 8], [2, 1, 8], [1, 5, 11], [1, 5, 10], [2, 1, 7], [2, 3, 7], [3]]
    print(show(run(7, entries, ops)))
    seed = [1912]
    entries = drawn_entries(seed, 300000, 100, 100000, 10000)
    ops = drawn_ops(seed, entries, 100, 100000)
    out = run(300000, entries, ops)
    full = sum(1 for r in out if len(r) == 5)
    print(f"the most: {len(out)} answers, {full} of five, checksum {fold(0, out)}")
    empty = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 4
        count = 1 + next_random(seed) % (n * 3)
        entries = drawn_entries(seed, n, 3, count, 5)
        calls = 1 + next_random(seed) % 20
        ops = drawn_ops(seed, entries, 3, calls)
        out = run(n, entries, ops)
        empty += sum(1 for r in out if not r)
        check = fold(check, out)
    print(f"3000 random cases: {empty} empty answers, checksum {check}")


main()
