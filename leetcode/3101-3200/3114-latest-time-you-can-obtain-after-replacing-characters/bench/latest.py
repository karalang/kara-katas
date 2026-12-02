# LeetCode #3114 bench -- the ★ arm's mirror: each '?' takes the largest digit
# that still leaves a valid time, left to right.


def find_latest_time(s):
    t = list(s)
    if t[0] == "?":
        t[0] = "1" if t[1] == "?" or t[1] <= "1" else "0"
    if t[1] == "?":
        t[1] = "1" if t[0] == "1" else "9"
    if t[3] == "?":
        t[3] = "5"
    if t[4] == "?":
        t[4] = "9"
    return "".join(t)


def minutes(time):
    d = [int(c) for c in time if c != ":"]
    return (d[0] * 10 + d[1]) * 60 + d[2] * 10 + d[3]


seed = 3114


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count = 1500000
    # a random valid time, each digit hidden behind '?' by a coin toss
    cases = []
    for _ in range(count):
        total = next_random() % 720
        time = f"{total // 60:02}:{total % 60:02}"
        hidden = ""
        for c in time:
            hidden += "?" if c != ":" and next_random() % 2 == 0 else c
        cases.append(hidden)
    check = 0
    for s in cases:
        check = (check * 31 + minutes(find_latest_time(s))) % 1000000007
    print(f"{count} patterns: checksum {check}")


main()
