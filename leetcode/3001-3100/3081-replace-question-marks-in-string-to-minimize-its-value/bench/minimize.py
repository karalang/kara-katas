# LeetCode #3081 bench -- the ★ arm: each question mark takes the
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


def main():
    count, size, rounds = 20, 100000, 4
    letters = "abcdefghijklmnopqrstuvwxyz"
    seed = 3081

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for _ in range(count):
        s = []
        for _ in range(size):
            s.append("?" if nr() % 2 == 0 else letters[nr() % 26])
        cases.append("".join(s))
    check = 0
    for rnd in range(rounds):
        for s in cases:
            for b in minimize_string_value(s).encode():
                check = (check * 131 + b) % 1000000007
            check = (check * 131 + 1 + rnd) % 1000000007
    print(f"{count} strings of {size} letters, {rounds} rounds: checksum {check}")


main()
