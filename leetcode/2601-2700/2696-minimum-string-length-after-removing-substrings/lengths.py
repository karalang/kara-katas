# LeetCode #2696: Minimum String Length After Removing Substrings --
# mirror of the ★ arm, lengths.kara. A stack of the letters kept: a
# letter that closes "AB" or "CD" with the top of the stack pops it.


def min_length(s):
    stack = []
    for c in s:
        if stack and ((stack[-1] == "A" and c == "B") or (stack[-1] == "C" and c == "D")):
            stack.pop()
        else:
            stack.append(c)
    return len(stack)


seed = 2696


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    fixed = ["ABFCACDB", "ACBBD", "AACDBB", "BA", "ABCDAB", "CABDB"]
    for s in fixed:
        print(f"{s} -> {min_length(s)}")
    letters = ["A", "B", "C", "D"]
    for count, most in [(2000, 12), (3, 2000)]:
        total = check = 0
        for _ in range(count):
            n = most if count == 3 else next_random() % most + 1
            s = ""
            for _ in range(n):
                if next_random() % 5 < 4:
                    s += letters[next_random() % 4]
                else:
                    s += "E"
            a = min_length(s)
            total += a
            check = (check * 1009 + a + n) % 1000000007
        print(f"{count} strings of up to {most} letters: total {total}, checksum {check}")


main()
