# LeetCode #3114 -- the ★ arm's mirror: each '?' takes the largest digit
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


def main():
    print(f"{find_latest_time('1?:?4')} {find_latest_time('0?:5?')} {find_latest_time('??:??')}")
    total = 0
    check = 0
    cases = 0
    for hour in range(12):
        for minute in range(60):
            time = f"{hour:02}:{minute:02}"
            for mask in range(16):
                hidden = ""
                digit = 0
                for c in time:
                    if c == ":":
                        hidden += ":"
                    else:
                        hidden += "?" if (mask >> digit) & 1 else c
                        digit += 1
                latest = minutes(find_latest_time(hidden))
                total += latest
                check = (check * 31 + latest) % 1000000007
                cases += 1
    print(f"{cases} patterns: minute sum {total}, checksum {check}")


main()
