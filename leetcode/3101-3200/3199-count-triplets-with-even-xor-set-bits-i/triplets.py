# LeetCode #3199 -- the parities arm in Python, mirrored line for line.


def split(values):
    odd = sum(1 for v in values if bin(v).count("1") % 2 == 1)
    return len(values) - odd, odd


def triplet_count(a, b, c):
    a_even, a_odd = split(a)
    b_even, b_odd = split(b)
    c_even, c_odd = split(c)
    return a_even * b_even * c_even + a_even * b_odd * c_odd + a_odd * b_even * c_odd + a_odd * b_odd * c_even


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw(n, top, seed):
    return [next_random(seed) % (top + 1) for _ in range(n)]


def main():
    cases = [([1], [2], [3]), ([1, 1], [2, 3], [1, 5]), ([0, 0], [0], [0, 0, 0]), ([1], [1], [1])]
    print("[" + ", ".join(str(triplet_count(a, b, c)) for a, b, c in cases) + "]")
    seed = [3199]
    wide = triplet_count(draw(100, 100, seed), draw(100, 100, seed), draw(100, 100, seed))
    hundreds = [100] * 100
    all_hundred = triplet_count(hundreds, hundreds, hundreds)
    bits = triplet_count(draw(100, 1, seed), draw(100, 1, seed), draw(100, 1, seed))
    print(f"[{wide}, {all_hundred}, {bits}]")
    total = 0
    check = 0
    for t in range(3000):
        top = 100 if t % 2 == 0 else 7
        na = 1 + next_random(seed) % 30
        nb = 1 + next_random(seed) % 30
        nc = 1 + next_random(seed) % 30
        count = triplet_count(draw(na, top, seed), draw(nb, top, seed), draw(nc, top, seed))
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"3000 random triples: count sum {total}, checksum {check}")


main()
