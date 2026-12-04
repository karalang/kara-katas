# LeetCode #3327 -- the bench, in Python, the same as palindromes.kara: one walk from the root writes the
# post-order string; each node's string is the stretch its subtree wrote.
# Manacher's algorithm over the string with `#` between letters gives each
# centre's radius, and a stretch is a palindrome when the radius at its
# centre covers it.
import sys

sys.setrecursionlimit(300000)


def walk(x, children, s, w):
    w["start"][x] = len(w["order"])
    for y in children[x]:
        walk(y, children, s, w)
    w["order"].append(s[x])
    w["finish"][x] = len(w["order"]) - 1


def find_answer(parent, s):
    n = len(parent)
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parent[i]].append(i)
    w = {"order": [], "start": [0] * n, "finish": [0] * n}
    walk(0, children, s.encode(), w)
    t = [35]
    for c in w["order"]:
        t.append(c)
        t.append(35)
    m = len(t)
    radius = [0] * m
    centre = 0
    right = 0
    for i in range(m):
        r = min(radius[2 * centre - i], right - i) if i < right else 0
        while i - r - 1 >= 0 and i + r + 1 < m and t[i - r - 1] == t[i + r + 1]:
            r += 1
        radius[i] = r
        if i + r > right:
            centre = i
            right = i + r
    st, fi = w["start"], w["finish"]
    return [radius[st[x] + fi[x] + 1] >= fi[x] - st[x] + 1 for x in range(n)]


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_letters(seed, n, top):
    letters = "abcdefghijklmnopqrstuvwxyz"
    return "".join(letters[next_random(seed) % top] for _ in range(n))


def main():
    # 18 trees of 100000 nodes, the constraints' most, all drawn before
    # any is answered: by turns each node's parent drawn from all the
    # nodes before it, or from the three just before it, so the tree is
    # deep; letters from the first 1 to 3
    seed = [3327]
    n = 100000
    cases = []
    for t in range(18):
        if t % 2 == 0:
            parent = [-1 if i == 0 else next_random(seed) % i for i in range(n)]
        else:
            parent = [-1 if i == 0 else max(0, i - 1 - next_random(seed) % 3) for i in range(n)]
        top = 1 + next_random(seed) % 3
        cases.append((parent, random_letters(seed, n, top)))
    yes = 0
    check = 0
    for parent, s in cases:
        for a in find_answer(parent, s):
            bit = 1 if a else 0
            yes += bit
            check = (check * 3 + bit + 1) % 1000000007
    print(f"{len(cases)} trees of 100000 nodes: {yes} palindromes, checksum {check}")


import threading
threading.stack_size(512 * 1024 * 1024)
th = threading.Thread(target=main)
th.start()
th.join()
