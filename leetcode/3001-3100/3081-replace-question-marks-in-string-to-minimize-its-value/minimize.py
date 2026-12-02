# LeetCode #3081 -- the ★ arm's mirror: each question mark takes the
# letter used least so far, the smallest on a tie; the chosen letters
# are sorted and written into the marks left to right.


def minimize_string_value(s):
    count = [0] * 26
    for c in s:
        if c != '?':
            count[ord(c) - ord('a')] += 1
    chosen = []
    for c in s:
        if c == '?':
            best = 0
            for l in range(1, 26):
                if count[l] < count[best]:
                    best = l
            count[best] += 1
            chosen.append(chr(ord('a') + best))
    chosen.sort()
    out = []
    nxt = 0
    for c in s:
        if c == '?':
            out.append(chosen[nxt])
            nxt += 1
        else:
            out.append(c)
    return "".join(out)


def value(t):
    seen = [0] * 26
    total = 0
    for c in t:
        l = ord(c) - ord('a')
        total += seen[l]
        seen[l] += 1
    return total


def fold(check, t):
    for b in t.encode():
        check = (check * 131 + b) % 1000000007
    return (check * 131 + 1) % 1000000007


def main():
    print(f"{minimize_string_value('???')} {minimize_string_value('a?a?')}")
    marks = minimize_string_value("?" * 100000)
    leaned = minimize_string_value("z" * 50000 + "?" * 50000)
    print(f"{value(marks)} {fold(0, marks)} {value(leaned)} {fold(0, leaned)}")
    letters = "abcdefghijklmnopqrstuvwxyz"
    seed = 3081

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = 0
    check = 0
    for _ in range(3000):
        alphabet = [3, 6, 26][nr() % 3]
        marked = [3, 6, 9][nr() % 3]
        n = 1 + nr() % 30
        s = ""
        for _ in range(n):
            s += "?" if nr() % 12 < marked else letters[nr() % alphabet]
        t = minimize_string_value(s)
        total += value(t)
        check = fold(check, t)
    print(f"3000 random strings: value sum {total}, checksum {check}")


main()
