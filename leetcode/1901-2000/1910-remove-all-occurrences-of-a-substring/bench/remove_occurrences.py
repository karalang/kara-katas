#!/usr/bin/env python3
# LeetCode #1910 bench -- Python: the star arm (stack of chars, suffix
# compare and truncate) on 200 rounds of 20000 chars over the
# alphabet abc from the LCG, part "abc".


def remove_occurrences(s, part):
    p = list(part)
    stack = []
    for c in s:
        stack.append(c)
        if len(stack) >= len(p) and stack[len(stack) - len(p):] == p:
            del stack[len(stack) - len(p):]
    return "".join(stack)


def main():
    seed = 1910
    check = 0
    for _ in range(200):
        chars = []
        for _ in range(20000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            chars.append(chr(ord("a") + (seed // 65536) % 3))
        got = remove_occurrences("".join(chars), "abc")
        check = (check * 131 + len(got)) % 1000000007
        for c in got:
            check = (check * 131 + ord(c)) % 1000000007
    print(f"200 rounds of 20000 chars: checksum {check}")


if __name__ == "__main__":
    main()
