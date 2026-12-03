# LeetCode #3211 -- the backtracking arm in Python, mirrored line for line.


def extend(n, prefix, found):
    if len(prefix) == n:
        found.append("".join(prefix))
        return
    if not (len(prefix) > 0 and prefix[-1] == "0"):
        prefix.append("0")
        extend(n, prefix, found)
        prefix.pop()
    prefix.append("1")
    extend(n, prefix, found)
    prefix.pop()


def valid_strings(n):
    found = []
    prefix = []
    extend(n, prefix, found)
    return found


def digest(s):
    a = 7
    for c in s.encode():
        a = (a * 131 + c) % 1000000007
    return a


def main():
    for n in range(1, 5):
        strings = sorted(valid_strings(n))
        print(f"{n}: [" + ", ".join(strings) + "]")
    counts = []
    check = 0
    for n in range(1, 19):
        strings = sorted(valid_strings(n))
        counts.append(len(strings))
        for s in strings:
            check = (check * 31 + digest(s)) % 1000000007
    print("[" + ", ".join(str(c) for c in counts) + "]")
    print(f"n of 1 to 18: {sum(counts)} strings, checksum {check}")


main()
