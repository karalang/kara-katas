# LeetCode #1957 bench: ten strings of 10^5 letters built once, five of
# all 26 letters in runs of 1 to 6 and five of two letters at random, then
# 1000 calls of the ★ arm, each on the string the checksum so far picks,
# its answer folded by its length and its middle letter.


def make_fancy_string(s):
    # a character is kept unless the last two kept are both the same as it
    out = []
    last = " "
    run = 0
    for c in s:
        if c == last:
            run += 1
        else:
            last = c
            run = 1
        if run <= 2:
            out.append(c)
    return "".join(out)


seed = 1957


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


strings = []
for k in range(10):
    s = []
    while len(s) < 100000:
        if k % 2 == 0:
            c = chr(ord("a") + next_random() % 26)
            run = 1 + next_random() % 6
            for _ in range(run):
                if len(s) < 100000:
                    s.append(c)
        else:
            s.append(chr(ord("a") + next_random() % 2))
    strings.append("".join(s))
check = 0
for _ in range(1000):
    out = make_fancy_string(strings[check % 10])
    mid = ord(out[len(out) // 2])
    check = (check * 31 + len(out) * 131 + mid) % 1000000007
print(f"1000 calls: checksum {check}")
