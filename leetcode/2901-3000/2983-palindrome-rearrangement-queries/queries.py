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


def fold(answers):
    yes = 0
    check = 0
    for x in answers:
        if x:
            yes += 1
        check = (check * 31 + (2 if x else 1)) % 1000000007
    return yes, check


def show(v):
    return "[" + ", ".join("true" if x else "false" for x in v) + "]"


def main():
    first = can_make_palindrome_queries("abcabc", [[1, 1, 3, 5], [0, 2, 5, 5]])
    second = can_make_palindrome_queries("abbcdecbba", [[0, 2, 7, 9]])
    third = can_make_palindrome_queries("acbcab", [[1, 2, 4, 5]])
    print(f"{show(first)} {show(second)} {show(third)}")
    SEED[0] = 2983
    s = near_palindrome(100000, 3, 0)
    queries = some_queries(100000, 200)
    yes, check = fold(can_make_palindrome_queries(s, queries))
    print(f"{yes} {check}")
    total = 0
    asked = 0
    check = 0
    for _ in range(20000):
        n = 2 * (1 + next_random() % 30)
        alphabet = [2, 3, 26][next_random() % 3]
        flips = next_random() % 3
        s = near_palindrome(n, alphabet, flips)
        queries = some_queries(n, 1 + next_random() % 10)
        asked += len(queries)
        yes, folded = fold(can_make_palindrome_queries(s, queries))
        total += yes
        check = (check * 31 + folded) % 1000000007
    print(f"20000 random strings: {total} of {asked} queries true, checksum {check}")


main()
