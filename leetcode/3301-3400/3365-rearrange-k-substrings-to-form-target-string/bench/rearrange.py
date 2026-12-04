# LeetCode #3365 -- the bench in Python, the ★ arm: s and t each cut into k pieces
# of the same length; the pieces of s can be put in t's order exactly
# when the two hold the same pieces as often, counted in a map, up for
# each piece of s and down for each piece of t, every count back at 0.


def is_possible_to_rearrange(s, t, k):
    m = len(s) // k
    counts = {}
    for i in range(0, len(s), m):
        a = s[i:i + m]
        b = t[i:i + m]
        counts[a] = counts.get(a, 0) + 1
        counts[b] = counts.get(b, 0) - 1
    return all(c == 0 for c in counts.values())


# ---- the bench ---------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 2 * 10^5 letters from the first 3, the constraints' most, and t as
    # s's pieces of 40 letters in another order, both drawn once; then 30
    # passes over every piece length m that divides 2 * 10^5, answering
    # with k = n / m
    seed = [3365]
    n = 200000
    s = "".join(chr(97 + next_random(seed) % 3) for _ in range(n))
    pieces = [s[i:i + 40] for i in range(0, n, 40)]
    for i in range(len(pieces) - 1, 0, -1):
        j = next_random(seed) % (i + 1)
        pieces[i], pieces[j] = pieces[j], pieces[i]
    t = "".join(pieces)
    lengths = [m for m in range(1, n + 1) if n % m == 0]
    count = 0
    check = 0
    for _ in range(30):
        for m in lengths:
            got = is_possible_to_rearrange(s, t, n // m)
            if got:
                count += 1
            check = (check * 31 + (2 if got else 1)) % 1000000007
    print(f"{30 * len(lengths)} rounds over 200000 letters: {count} true, checksum {check}")


main()
