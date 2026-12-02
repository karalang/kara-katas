# LeetCode #3008: Find Beautiful Indices in the Given Array II -- the
# bench twin of indices.kara: the places where a and b start by
# Knuth-Morris-Pratt, then one pointer into b's places walked forward
# with the a places.


def kmp_starts(s, p):
    m = len(p)
    fail = [0] * m
    q = 0
    for i in range(1, m):
        while q > 0 and p[i] != p[q]:
            q = fail[q - 1]
        if p[i] == p[q]:
            q += 1
        fail[i] = q
    found = []
    q = 0
    for i in range(len(s)):
        while q > 0 and s[i] != p[q]:
            q = fail[q - 1]
        if s[i] == p[q]:
            q += 1
        if q == m:
            found.append(i + 1 - m)
            q = fail[q - 1]
    return found


def beautiful_indices(s, a, b, k):
    text = s.encode()
    at_a = kmp_starts(text, a.encode())
    at_b = kmp_starts(text, b.encode())
    answer = []
    j = 0
    for i in at_a:
        while j < len(at_b) and at_b[j] < i - k:
            j += 1
        if j < len(at_b) and at_b[j] <= i + k:
            answer.append(i)
    return answer


seed = 3008


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, n, rounds = 10, 500000, 12
    cases = []
    for _ in range(count):
        letters = 2 + next_random() % 2
        s = "".join(chr(ord("a") + next_random() % letters) for _ in range(n))
        la = 1 + next_random() % 20
        at = next_random() % (n - la)
        a = s[at:at + la]
        lb = 1 + next_random() % 20
        bt = next_random() % (n - lb)
        b = s[bt:bt + lb]
        cases.append((s, a, b, 1 + next_random() % 100000))
    check = 0
    for rnd in range(rounds):
        for s, a, b, k in cases:
            found = beautiful_indices(s, a, b, k)
            last = found[-1] if found else -1
            check = (check * 31 + len(found) + last + rnd) % 1000000007
    print(f"{count} strings of {n} letters, {rounds} rounds: checksum {check}")


main()
