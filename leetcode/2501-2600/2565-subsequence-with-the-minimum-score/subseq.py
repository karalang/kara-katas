# LeetCode #2565: Subsequence With the Minimum Score -- Python mirror of
# the ★ arm: the greedy match of each prefix of t from the front of s and
# of each suffix from the back, then one pointer j following i up to find
# the shortest run t[i:j] whose removal leaves a subsequence.


def minimum_score(s, t):
    n, m = len(s), len(t)
    left = [n + 1] * (m + 1)
    left[0] = 0
    p = 0
    for k in range(m):
        while p < n and s[p] != t[k]:
            p += 1
        if p == n:
            break
        p += 1
        left[k + 1] = p
    right = [-1] * (m + 1)
    right[m] = n
    q = n
    for k in range(m - 1, -1, -1):
        while q > 0 and s[q - 1] != t[k]:
            q -= 1
        if q == 0:
            break
        q -= 1
        right[k] = q
    best = m
    j = 0
    for i in range(m + 1):
        if left[i] > n:
            break
        j = max(j, i)
        while right[j] < left[i]:
            j += 1
        best = min(best, j - i)
    return best


seed = 2565


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def word(length, letters):
    return ''.join('abcd'[next_random() % letters] for _ in range(length))


fixed = [("abacaba", "bzaa"), ("cde", "xyz"), ("abc", "abc"), ("a", "b"), ("aaaa", "aaaaa"), ("ab", "ba"), ("abcbd", "bdab")]
for s, t in fixed:
    print(f"{s}, {t} -> {minimum_score(s, t)}")
for count, most, letters in [(2000, 10, 2), (20, 100, 3)]:
    total = 0
    check = 0
    for c in range(count):
        kinds = letters + c % 2
        n = next_random() % most + 1
        s = word(n, kinds)
        m = next_random() % most + 1
        t = word(m, kinds)
        answer = minimum_score(s, t)
        total += answer
        check = (check * 31 + answer) % 1000000007
    print(f"{count} pairs of up to {most} letters: total {total}, checksum {check}")
