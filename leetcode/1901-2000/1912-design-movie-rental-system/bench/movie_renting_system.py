# LeetCode #1912: Design Movie Rental System --
# the bench in Python: the ★ arm over 12 rounds, as movie_renting_system.kara;
# each sorted set is a list kept in order with bisect, as Python has no
# ordered set.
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


def fold(check, answer):
    c = (check * 31 + len(answer)) % 1000000007
    for x in answer:
        c = (c * 31 + x + 1) % 1000000007
    return c


def main():
    seed = [1912]
    work = []
    for _ in range(4):
        entries = drawn_entries(seed, 300000, 100, 100000, 10000)
        ops = drawn_ops(seed, entries, 100, 100000)
        work.append((entries, ops))
    check = 0
    for i in range(12):
        entries, ops = work[(check + i) % 4]
        sys_ = MovieRentingSystem(300000, entries)
        for op in ops:
            if op[0] == 0:
                check = fold(check, sys_.search(op[1]))
            elif op[0] == 1:
                sys_.rent(op[1], op[2])
            elif op[0] == 2:
                sys_.drop(op[1], op[2])
            else:
                for pair in sys_.report():
                    check = fold(check, pair)
    print(f"12 rounds: checksum {check}")


main()
