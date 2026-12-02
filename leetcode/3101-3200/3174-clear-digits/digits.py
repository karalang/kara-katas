# Mirror of digits.kara (the ★ arm): the letters kept as a stack, each
# digit popping the nearest.


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def draw(n, letters, digits, seed):
    s = []
    open_ = 0
    for _ in range(n):
        if open_ > 0 and next_random(seed) % 100 < digits:
            s.append(chr(ord('0') + next_random(seed) % 10))
            open_ -= 1
        else:
            s.append(chr(ord('a') + next_random(seed) % letters))
            open_ += 1
    return "".join(s)


def clear_digits(s):
    kept = []
    for c in s:
        if c.isdigit():
            if kept:
                kept.pop()
        else:
            kept.append(c)
    return "".join(kept)


def fold(text, check):
    c = check
    for b in text.encode():
        c = (c * 31 + b) % 1000000007
    return c


def main():
    examples = ["abc", "cb34", "ab12", "ab1c2d", "a1b2c3xyz"]
    print(" ".join(f'"{clear_digits(s)}"' for s in examples))
    seed = [3174]
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random(seed) % 100
        letters = 1 + next_random(seed) % 26
        digits = next_random(seed) % 60
        left = clear_digits(draw(n, letters, digits, seed))
        total += len(left)
        check = fold(left, check)
    print(f"20000 random strings: {total} characters, checksum {check}")


main()
