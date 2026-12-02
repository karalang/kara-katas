# LeetCode #3076 -- the ★ arm's mirror: each word's substrings by
# length, shortest first, and at the first length where any is found in
# no other word, the smallest of those.


def shortest_substrings(arr):
    answer = []
    for i, word in enumerate(arr):
        found = ""
        for length in range(1, len(word) + 1):
            for start in range(len(word) - length + 1):
                piece = word[start:start + length]
                elsewhere = any(j != i and piece in other for j, other in enumerate(arr))
                if not elsewhere and (found == "" or piece < found):
                    found = piece
            if found != "":
                break
        answer.append(found)
    return answer


def shown(answer):
    return "[" + ", ".join(f'"{s}"' for s in answer) + "]"


def main():
    seed = 3076

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    letters = "abcdefghijklmnopqrstuvwxyz"

    def random_word(alphabet, length):
        return "".join(letters[nr() % alphabet] for _ in range(length))

    print(f"{shown(shortest_substrings(['cab', 'ad', 'bad', 'c']))} {shown(shortest_substrings(['abc', 'bcd', 'abcd']))}")
    words = [random_word(26, 20) for _ in range(100)]
    long = shortest_substrings(words)
    same = shortest_substrings(["a" * 20] * 100)
    empty = sum(1 for s in same if s == "")
    print(f"{long[0]} {long[99]} {sum(len(s) for s in long)}, {empty} empty")
    total = 0
    blanks = 0
    check = 0
    for _ in range(3000):
        alphabet = [2, 3, 26][nr() % 3]
        n = 2 + nr() % 7
        arr = []
        for _ in range(n):
            length = 1 + nr() % 8
            arr.append(random_word(alphabet, length))
        for answer in shortest_substrings(arr):
            total += len(answer)
            if answer == "":
                blanks += 1
            for b in answer.encode():
                check = (check * 131 + b) % 1000000007
            check = (check * 131 + 1) % 1000000007
    print(f"3000 random arrays: answer length {total}, {blanks} empty, checksum {check}")


main()
