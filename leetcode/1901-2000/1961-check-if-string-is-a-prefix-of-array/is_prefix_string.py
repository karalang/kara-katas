# LeetCode #1961: Check If String Is a Prefix of Array -- the ★ arm in Python


def is_prefix_string(s, words):
    joined = ""
    for w in words:
        joined += w
        if len(joined) >= len(s):
            return joined == s
    return False


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_word(n, k):
    return "".join(chr(ord("a") + next_random() % k) for _ in range(n))


def b(x):
    return "true" if x else "false"


def main():
    global seed
    p = is_prefix_string
    print(b(p("iloveleetcode", ["i", "love", "leetcode", "apples"])), b(p("iloveleetcode", ["apples", "i", "love", "leetcode"])))
    print(b(p("abc", ["a", "b", "c"])), b(p("ab", ["a", "bc"])), b(p("abcd", ["a", "bc"])), b(p("z", ["z"])), b(p("aa", ["a", "a", "a"])), b(p("a", ["aa"])))
    seed = 1961
    words = [random_word(20, 26) for _ in range(100)]
    fifty = "".join(words[:50])
    changed = fifty[:999] + ("y" if fifty.endswith("z") else "z")
    inside = "".join(words[:49]) + words[49][:10]
    print(f"the most: {b(p(fifty, words))} {b(p(changed, words))} {b(p(inside, words))} {len(inside)}")
    check = 0
    yes = 0
    for _ in range(3000):
        n = 1 + next_random() % 6
        ws = []
        for _ in range(n):
            ln = 1 + next_random() % 3
            ws.append(random_word(ln, 2))
        k = 1 + next_random() % n
        s = "".join(ws[:k])
        spoil = next_random() % 6
        if spoil == 0 and len(s) > 1:
            s = s[:-1]
        elif spoil == 1:
            s += "a"
        elif spoil == 2:
            at = next_random() % len(s)
            flipped = "b" if s[at] == "a" else "a"
            s = s[:at] + flipped + s[at + 1:]
        ok = p(s, ws)
        if ok:
            yes += 1
        check = (check * 31 + (1 if ok else 2)) % 1000000007
    print(f"3000 random cases: {yes} true, checksum {check}")


main()
