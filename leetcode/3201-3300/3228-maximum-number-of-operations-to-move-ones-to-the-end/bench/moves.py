# LeetCode #3228 -- to take the most operations, move the leftmost
# movable 1 first, so every 1 stops at each block of 0s on its way to
# the end: a 1 costs one operation per block of 0s to its right. Read
# left to right, each block of 0s that starts just after a 1 is crossed
# by every 1 seen so far. O(n)


def max_operations(s):
    ones = 0
    total = 0
    previous = "0"
    for c in s:
        if c == "1":
            ones += 1
        elif previous == "1":
            total += ones
        previous = c
    return total



def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    seed = [3228]
    strings = []
    for _ in range(20):
        one_in = 2 + next_random(seed) % 5
        strings.append("".join("1" if next_random(seed) % one_in == 0 else "0" for _ in range(100000)))
    total = 0
    check = 0
    for _ in range(40):
        for s in strings:
            moves = max_operations(s)
            total += moves
            check = (check * 31 + moves) % 1000000007
    print(f"20 strings of 100000 digits, 40 rounds: operation sum {total}, checksum {check}")


main()
