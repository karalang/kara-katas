# Mirror of digits.kara's bench (the ★ arm).


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def clear_digits(s):
    kept = []
    for c in s:
        if c.isdigit():
            if kept:
                kept.pop()
        else:
            kept.append(c)
    return "".join(kept)


def main():
    seed = [3174]
    strings = []
    for t in range(30000):
        letters = 1 + t % 26
        digits = t % 50
        s = []
        open_ = 0
        for _ in range(100):
            if open_ > 0 and next_random(seed) % 100 < digits:
                s.append(chr(ord('0') + next_random(seed) % 10))
                open_ -= 1
            else:
                s.append(chr(ord('a') + next_random(seed) % letters))
                open_ += 1
        strings.append("".join(s))
    total = 0
    check = 0
    for _ in range(12):
        for s in strings:
            left = clear_digits(s)
            total += len(left)
            for b in left.encode():
                check = (check * 31 + b) % 1000000007
    print(f"30000 strings of 100 characters, 12 rounds: {total} characters, checksum {check}")


main()
