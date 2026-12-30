# LeetCode #3694: Distinct Points Reachable
# After Substring Removal -- the star arm
# mirrored in Python. Given a string s of
# moves U/D/L/R from the origin and an integer
# k, remove exactly one contiguous substring
# of length k and count the distinct final
# coordinates. The final point is the total
# displacement minus the removed window's
# displacement, and the window slides. The
# output is byte-identical to the Kara arms.
#

DELTAS = {"U": (0, 1), "D": (0, -1),
          "L": (-1, 0), "R": (1, 0)}


def distinct_points(s, k):
    n = len(s)
    if k < 1 or k > n:
        return 0
    total_x = 0
    total_y = 0
    for c in s:
        dx, dy = DELTAS.get(c, (0, 0))
        total_x += dx
        total_y += dy
    win_x = 0
    win_y = 0
    for c in s[:k]:
        dx, dy = DELTAS.get(c, (0, 0))
        win_x += dx
        win_y += dy
    seen = {(total_x - win_x,
              total_y - win_y)}
    for start in range(1, n - k + 1):
        out = DELTAS.get(s[start - 1], (0, 0))
        inn = DELTAS.get(s[start + k - 1],
                         (0, 0))
        win_x += inn[0] - out[0]
        win_y += inn[1] - out[1]
        seen.add((total_x - win_x,
                  total_y - win_y))
    return len(seen)


def fold(check, val):
    return (check * 131 + val) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(rng):
    s = "".join(
        "UDLR"[rng.next() % 4]
        for _ in range(1000))
    k = 1 + rng.next() % 1000
    return s, k


def random_case(rng):
    n = 1 + rng.next() % 20
    s = "".join(
        "UDLR"[rng.next() % 4]
        for _ in range(n))
    k = 1 + rng.next() % n
    return s, k


def main():
    cases = [
        ("LUL", 1),
        ("UDLR", 4),
        ("UU", 1),
        ("", 1),
        ("U", 1),
        ("U", 0),
        ("U", 2),
        ("UD", 1),
        ("UD", 2),
        ("LR", 1),
        ("UL", 1),
        ("UUU", 1),
        ("UUU", 2),
        ("UDU", 1),
        ("UDUD", 2),
        ("URDL", 2),
        ("URDL", 1),
        ("RRUU", 2),
        ("RRLL", 1),
        ("RRLL", 2),
        ("UDLRUDLR", 4),
        ("UUUDDD", 3),
        ("LUL", 2),
        ("LUL", 3),
        ("RURU", 2),
        ("RURU", 1),
        ("DDDD", 2),
        ("ULDR", 2),
        ("UXR", 1),
        ("URD", 2),
        ("UUUR", 3),
    ]
    print(" ".join(
        f"[{distinct_points(s, k)}]"
        for s, k in cases))
    rng = Lcg(3694)
    big = 0
    for _ in range(100):
        s, k = big_case(rng)
        big = fold(big, distinct_points(s, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3694)
    check = 0
    for _ in range(1000):
        s, k = random_case(rng)
        check = fold(
            check, distinct_points(s, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
