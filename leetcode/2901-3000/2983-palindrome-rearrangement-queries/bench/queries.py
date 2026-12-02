# LeetCode #2983: Palindrome Rearrangement Queries -- the mirror of
# queries.kara: the string folded in half, prefix counts per letter, and
# each query's two pools checked against what the lone free sides ask.


def count_in(pre, letter, lo, hi):
    return 0 if lo > hi else pre[letter][hi + 1] - pre[letter][lo]


def outside(lo, hi, cut_lo, cut_hi):
    if cut_hi < lo or cut_lo > hi:
        return [(lo, hi)]
    parts = []
    if lo < cut_lo:
        parts.append((lo, cut_lo - 1))
    if cut_hi < hi:
        parts.append((cut_hi + 1, hi))
    return parts


def can_make_palindrome_queries(s, queries):
    n = len(s)
    m = n // 2
    left = [ord(s[i]) - 97 for i in range(m)]
    right = [ord(s[n - 1 - i]) - 97 for i in range(m)]
    pre_left = [[0] * (m + 1) for _ in range(26)]
    pre_right = [[0] * (m + 1) for _ in range(26)]
    differ = [0] * (m + 1)
    for i in range(m):
        for c in range(26):
            pre_left[c][i + 1] = pre_left[c][i]
            pre_right[c][i + 1] = pre_right[c][i]
        pre_left[left[i]][i + 1] += 1
        pre_right[right[i]][i + 1] += 1
        differ[i + 1] = differ[i] + (1 if left[i] != right[i] else 0)

    def mismatched(lo, hi):
        return 0 if lo > hi else differ[hi + 1] - differ[lo]

    answers = []
    for q in queries:
        a, bb = q[0], q[1]
        c, d = n - 1 - q[3], n - 1 - q[2]
        shared = mismatched(max(a, c), min(bb, d))
        ok = mismatched(a, bb) + mismatched(c, d) - shared == differ[m]
        only_left = outside(a, bb, c, d)
        only_right = outside(c, d, a, bb)
        for letter in range(26):
            if not ok:
                break
            pool_left = count_in(pre_left, letter, a, bb)
            pool_right = count_in(pre_right, letter, c, d)
            ask_left = sum(count_in(pre_right, letter, lo, hi) for lo, hi in only_left)
            ask_right = sum(count_in(pre_left, letter, lo, hi) for lo, hi in only_right)
            ok = ask_left <= pool_left and ask_right <= pool_right and pool_left - ask_left == pool_right - ask_right
        answers.append(ok)
    return answers


SEED = [0]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def near_palindrome(n, alphabet, flips):
    m = n // 2
    b = [97] * n
    for i in range(m):
        c = 97 + next_random() % alphabet
        b[i] = c
        b[n - 1 - i] = c
    for half in range(2):
        lo = half * m + next_random() % m
        hi = lo + next_random() % (half * m + m - lo)
        for i in range(hi, lo, -1):
            j = lo + next_random() % (i - lo + 1)
            b[i], b[j] = b[j], b[i]
    for _ in range(flips):
        at = next_random() % n
        b[at] = 97 + next_random() % alphabet
    return "".join(map(chr, b))


def some_queries(n, k):
    m = n // 2
    queries = []
    for _ in range(k):
        a = next_random() % m
        b = a + next_random() % (m - a)
        c = m + next_random() % m
        d = c + next_random() % (n - c)
        queries.append([a, b, c, d])
    return queries


def main():
    count, rounds = 5, 2
    SEED[0] = 2983
    cases = []
    for _ in range(count):
        s = near_palindrome(100000, 3, 0)
        queries = some_queries(100000, 100000)
        cases.append((s, queries))
    check = 0
    for rnd in range(rounds):
        for s, queries in cases:
            for x in can_make_palindrome_queries(s, queries):
                check = (check * 31 + (2 if x else 1) + rnd) % 1000000007
    print(f"{count} strings of 100000 letters with 100000 queries, {rounds} rounds: checksum {check}")


main()
