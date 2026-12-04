# LeetCode #3327 -- the ★ arm in Python: one walk from the root writes the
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


def fold(answer):
    yes = 0
    check = 0
    for a in answer:
        bit = 1 if a else 0
        yes += bit
        check = (check * 3 + bit + 1) % 1000000007
    return f"{yes} of {len(answer)}, checksum {check}"


def fmt(xs):
    return "[" + ", ".join("true" if x else "false" for x in xs) + "]"


def main():
    examples = [
        ([-1, 0, 0, 1, 1, 2], "aababa"),
        ([-1, 0, 0, 0, 0], "aabcb"),
        ([-1], "z"),
        ([-1, 0, 1, 2, 3], "abcba"),
    ]
    for parent, s in examples:
        print(fmt(find_answer(parent, s)))
    seed = [3327]
    n = 100000
    path = [i - 1 for i in range(n)]
    star = [-1 if i == 0 else 0 for i in range(n)]
    tree = [-1 if i == 0 else next_random(seed) % i for i in range(n)]
    cases = [(path, "a" * n)]
    cases.append((star, random_letters(seed, n, 2)))
    cases.append((tree, random_letters(seed, n, 2)))
    for parent, s in cases:
        print(fold(find_answer(parent, s)))
    yes = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 60
        top = 1 + next_random(seed) % 3
        parent = [-1 if i == 0 else next_random(seed) % i for i in range(n)]
        s = random_letters(seed, n, top)
        for a in find_answer(parent, s):
            bit = 1 if a else 0
            yes += bit
            check = (check * 3 + bit + 1) % 1000000007
    print(f"2000 random trees: {yes} palindromes, checksum {check}")


import threading
threading.stack_size(512 * 1024 * 1024)
th = threading.Thread(target=main)
th.start()
th.join()
