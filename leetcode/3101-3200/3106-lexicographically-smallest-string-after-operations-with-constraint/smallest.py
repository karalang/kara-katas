# LeetCode #3106 -- the ★ arm's mirror: greedy from the left, each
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
    print(f"{get_smallest_string('zbbz', 3)} {get_smallest_string('xaxcd', 4)} {get_smallest_string('lol', 0)}")
    long = "".join(chr(97 + next_random() % 26) for _ in range(2000))
    low = get_smallest_string(long, 2000)
    high = get_smallest_string(long, 20000)
    print(f"{low[:40]} {digest(low)} {digest(high)}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 30
        s = "".join(chr(97 + next_random() % 26) for _ in range(n))
        k = next_random() % 61
        d = digest(get_smallest_string(s, k))
        total += d
        check = (check * 31 + d) % 1000000007
    print(f"20000 random strings: digest sum {total}, checksum {check}")


main()
