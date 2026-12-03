# Mirror of strings.kara (the ★ arm) and its bench.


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


def main():
    total = 0
    check = 0
    for r in range(1200):
        strings = valid_strings(18)
        at = r % 18
        letters = 0
        for s in strings:
            letters += ord(s[at])
        total += len(strings)
        check = (check * 31 + letters) % 1000000007
    print(f"n = 18, 1200 rounds: string sum {total}, checksum {check}")


main()
