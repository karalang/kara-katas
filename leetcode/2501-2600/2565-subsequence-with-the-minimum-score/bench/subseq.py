# LeetCode #2565 bench, Python: the ★ arm (greedy matches of t from the
# front and the back of s, then one pointer following another) over 600
# pairs of 3000 and 2000 letters, 10 passes.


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


def word(length):
    return ['abc'[next_random() % 3] for _ in range(length)]


NEXT = {'a': 'b', 'b': 'c', 'c': 'a'}
pairs = []
for _ in range(600):
    s = word(3000)
    pairs.append((s, word(2000)))
n = len(pairs)
check = 0
for p in range(10):
    for s, t in pairs:
        i = next_random() % 3000
        s[i] = NEXT[s[i]]
        j = next_random() % 2000
        t[j] = NEXT[t[j]]
    start = check % n
    for i in range(n):
        s, t = pairs[(start + i) % n]
        v = minimum_score(''.join(s), ''.join(t))
        check = (check * 31 + v + p) % 1000000007
print(f"10 passes over 600 pairs of 3000 and 2000 letters: checksum {check}")
