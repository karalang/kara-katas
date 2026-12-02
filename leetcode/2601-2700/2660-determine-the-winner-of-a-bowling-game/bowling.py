# LeetCode #2660: Determine the Winner of a Bowling Game -- Python mirror
# of the ★ arm. Each player's turn counts double when either of that
# player's two turns before it was a strike of 10; the larger total wins,
# 1 or 2, and equal totals give 0.


def score(pins):
    total = 0
    for i in range(len(pins)):
        doubled = (i >= 1 and pins[i - 1] == 10) or (i >= 2 and pins[i - 2] == 10)
        total += 2 * pins[i] if doubled else pins[i]
    return total


def is_winner(a, b):
    sa, sb = score(a), score(b)
    if sa > sb:
        return 1
    if sb > sa:
        return 2
    return 0


seed = 2660


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [([4, 10, 7, 9], [6, 5, 2, 3]), ([3, 5, 7, 6], [8, 10, 10, 2]), ([2, 3], [4, 1]),
             ([1, 1, 1, 10, 10, 10, 10], [10, 10, 10, 10, 1, 1, 1]), ([10], [10]),
             ([10, 0, 1], [5, 5, 1]), ([10, 10, 10], [10, 9, 10])]
    for a, b in fixed:
        print(f"{show(a)} {show(b)} -> {is_winner(a, b)}")
    for count, most in [(2000, 10), (3, 1000)]:
        wins = [0, 0, 0]
        check = 0
        for _ in range(count):
            n = most if count == 3 else next_random() % most + 1
            a, b = [], []
            for _ in range(n):
                a.append(10 if next_random() % 10 < 3 else next_random() % 10)
                b.append(10 if next_random() % 10 < 3 else next_random() % 10)
            answer = is_winner(a, b)
            wins[answer] += 1
            check = (check * 1009 + answer + 1) % 1000000007
        print(f"{count} games of up to {most} turns: ties {wins[0]}, first {wins[1]}, second {wins[2]}, checksum {check}")


if __name__ == "__main__":
    main()
