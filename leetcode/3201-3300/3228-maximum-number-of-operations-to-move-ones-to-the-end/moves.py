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


def digits(count, one_in, seed):
    return "".join("1" if next_random(seed) % one_in == 0 else "0" for _ in range(count))


def main():
    cases = ["1001101", "00111", "0", "1", "000111", "1010100"]
    answers = [max_operations(s) for s in cases]
    print("[" + ", ".join(map(str, answers)) + "]")
    seed = [3228]
    alternate = "10" * 50000
    front = "1" * 50000 + "0" * 50000
    random = digits(100000, 3, seed)
    print(f"[{max_operations(alternate)}, {max_operations(front)}, {max_operations(random)}]")
    total = 0
    check = 0
    for _ in range(3000):
        count = 1 + next_random(seed) % 40
        one_in = 1 + next_random(seed) % 6
        s = digits(count, one_in, seed)
        moves = max_operations(s)
        total += moves
        check = (check * 31 + moves * count + one_in) % 1000000007
    print(f"3000 random strings: operation sum {total}, checksum {check}")


main()
