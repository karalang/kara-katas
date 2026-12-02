# LeetCode #3106 bench -- the ★ arm's mirror: greedy from the left, each
# letter to 'a' when the budget covers its cyclic distance, else pulled
# down by the whole budget.


def get_smallest_string(s, k):
    left = k
    out = []
    for ch in s:
        up = ord(ch) - 97
        to_a = min(up, 26 - up)
        if to_a <= left:
            left -= to_a
            out.append("a")
        else:
            out.append(chr(ord(ch) - left))
            left = 0
    return "".join(out)


seed = 3106


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def digest(t):
    h = 0
    for ch in t:
        h = (h * 131 + ord(ch)) % 1000000007
    return h


def main():
    count, size = 12, 400000
    cases = []
    for _ in range(count):
        cases.append("".join(chr(97 + next_random() % 26) for _ in range(size)))
    check = 0
    for r, s in enumerate(cases):
        # five budgets, 260000 apart, from 20000 r
        for j in range(5):
            k = 20000 * r + 260000 * j
            check = (check * 31 + digest(get_smallest_string(s, k))) % 1000000007
    print(f"{count} strings of {size} letters, 5 budgets each: checksum {check}")


main()
