#!/usr/bin/env python3
# Bench for LeetCode #3582: the star arm on 100000 captions of length
# 150 (the constraint ceiling), generated in the loop from the LCG (seed
# 3582, continuing across cases): each character from one draw t -- a
# space when t % 8 == 0, otherwise the letter (t / 8) % 26, uppercase
# exactly when (t / 208) % 2 == 1 -- so most tags hit the 100-character
# truncation. Generation is inside the timed region for every
# implementation. The sink folds every tag as in the harness: its
# length, then each character's code, every step check = (check * 131 +
# got % 1000000007 + 1) % 1000000007, and prints "100000 cases: checksum
# N".


def generate_tag(caption):
    out = ["#"]
    in_word = False
    seen_word = False
    for c in caption:
        if len(out) >= 100:
            break
        if c.isalpha():
            if in_word:
                out.append(c.lower())
            elif seen_word:
                out.append(c.upper())
                in_word = True
            else:
                out.append(c.lower())
                seen_word = True
                in_word = True
        else:
            in_word = False
    return "".join(out)


def fold_check(check, got):
    return (check * 131 + got % 1000000007 + 1) % 1000000007


def fold_str(check, got):
    check = fold_check(check, len(got))
    for c in got:
        check = fold_check(check, ord(c))
    return check


def main():
    seed = 3582
    check = 0
    for _case in range(100000):
        caption = []
        for _i in range(150):
            seed = (seed * 1103515245 + 12345) % 2147483648
            t = seed // 65536
            if t % 8 == 0:
                caption.append(" ")
            elif (t // 208) % 2 == 0:
                caption.append(chr(97 + (t // 8) % 26))
            else:
                caption.append(chr(65 + (t // 8) % 26))
        check = fold_str(check, generate_tag("".join(caption)))
    print(f"100000 cases: checksum {check}")


if __name__ == "__main__":
    main()
