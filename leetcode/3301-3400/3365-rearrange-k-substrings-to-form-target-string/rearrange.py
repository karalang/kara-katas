# LeetCode #3365 -- the ★ arm in Python: s and t each cut into k pieces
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


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_word(seed, length, letters):
    return "".join(chr(97 + next_random(seed) % letters) for _ in range(length))


def shuffled_pieces(seed, s, k):
    m = len(s) // k
    pieces = [s[i:i + m] for i in range(0, len(s), m)]
    for i in range(k - 1, 0, -1):
        j = next_random(seed) % (i + 1)
        pieces[i], pieces[j] = pieces[j], pieces[i]
    return "".join(pieces)


def shuffled_letters(seed, s):
    letters = list(s)
    for i in range(len(letters) - 1, 0, -1):
        j = next_random(seed) % (i + 1)
        letters[i], letters[j] = letters[j], letters[i]
    return "".join(letters)


def main():
    # LeetCode's three examples and three more: one letter a piece, the
    # whole string one piece with t another order of it, and pieces that
    # hold the same letters in another order
    examples = [
        ("abcd", "cdab", 2),
        ("aabbcc", "bbaacc", 3),
        ("aabbcc", "bbaacc", 2),
        ("kara", "arka", 4),
        ("kara", "arka", 1),
        ("abab", "baba", 2),
    ]
    print("[" + ", ".join(str(is_possible_to_rearrange(*e)).lower() for e in examples) + "]")
    # 2 * 10^5 letters, the constraints' most: one letter a piece; 1000
    # pieces in another order; and the same with t's first and last
    # letters swapped
    seed = [3365]
    n = 200000
    s = random_word(seed, n, 3)
    t = shuffled_pieces(seed, s, 1000)
    swapped = t[-1] + t[1:-1] + t[0]
    big = [
        is_possible_to_rearrange(s, shuffled_letters(seed, s), n),
        is_possible_to_rearrange(s, t, 1000),
        is_possible_to_rearrange(s, swapped, 1000),
    ]
    print("[" + ", ".join(str(b).lower() for b in big) + "]")
    # 2000 random strings, k from 1 to 6 pieces of 1 to 5 letters from
    # the first 1 to 3, t either s's pieces in another order or s's
    # letters in another order
    count = 0
    check = 0
    for _ in range(2000):
        k = 1 + next_random(seed) % 6
        m = 1 + next_random(seed) % 5
        letters = 1 + next_random(seed) % 3
        s = random_word(seed, k * m, letters)
        if next_random(seed) % 2 == 0:
            t = shuffled_pieces(seed, s, k)
        else:
            t = shuffled_letters(seed, s)
        got = is_possible_to_rearrange(s, t, k)
        if got:
            count += 1
        check = (check * 31 + (2 if got else 1)) % 1000000007
    print(f"2000 random strings: {count} true, checksum {check}")


main()
