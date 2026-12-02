# LeetCode #2696: Minimum String Length After Removing Substrings --
# benchmark. The ★ arm's stack of the letters kept. The same workload as
# lengths.kara, lengths.rs, lengths.c and go-seq/main.go.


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


def draw():
    if next_random() % 20 < 19:
        return "ABCD"[next_random() % 4]
    return "E"


def main():
    n = 1000000
    letters = [draw() for _ in range(n)]
    check = 0
    for p in range(50):
        for _ in range(1000):
            k = next_random() % n
            letters[k] = draw()
        s = "".join(letters)
        check = (check * 1009 + min_length(s) + p) % 1000000007
    print(f"50 passes over {n} letters: checksum {check}")


main()
