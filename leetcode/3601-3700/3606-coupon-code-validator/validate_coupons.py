#!/usr/bin/env python3
# LeetCode #3606: Coupon Code
# Validator -- Python mirror of the
# star arm. Filter to (rank, code)
# pairs, sort by the tuple key,
# project the codes out. Only the
# first min(len) entries are
# considered. The output is byte-
# identical to the Kara arms.

RANKS = {"electronics": 0, "grocery": 1,
         "pharmacy": 2, "restaurant": 3}


def valid_code(code):
    return bool(code) and all(
        c.isascii() and (c.isalnum() or c == "_")
        for c in code)


def validate_coupons(code, business_line,
                     is_active):
    n = min(len(code), len(business_line),
            len(is_active))
    pairs = [(RANKS[business_line[i]], code[i])
             for i in range(n)
             if is_active[i]
             and business_line[i] in RANKS
             and valid_code(code[i])]
    pairs.sort(key=lambda p: (p[0], p[1]))
    return [c for _rank, c in pairs]


def fold(check, val):
    return (check * 131 + val) % 1000000007


def fold_result(check, ans):
    check = fold(check, len(ans))
    for code in ans:
        check = fold(check, len(code))
        for c in code:
            check = fold(check, ord(c))
    return check


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


OPTIONS = ["electronics", "grocery",
           "pharmacy", "restaurant",
           "invalid", "Electronics", ""]


def big_case(t):
    alphabet = "ABZabz09_@-MmQq "
    n = 1 + t % 12
    code, line, active = [], [], []
    for i in range(n):
        length = 1 + (i + t) % 6
        code.append("".join(
            alphabet[(i * 5 + j * 7 + t * 3) % 16]
            for j in range(length)))
        line.append(OPTIONS[(i * 2 + t) % 7])
        active.append((i + t) % 3 != 0)
    return code, line, active


def random_case(rng):
    alphabet = "ABZabz09_@- "
    n = 1 + rng.next() % 10
    code, line, active = [], [], []
    for _i in range(n):
        length = rng.next() % 7
        code.append("".join(
            alphabet[rng.next() % 12]
            for _j in range(length)))
        line.append(OPTIONS[rng.next() % 7])
        active.append(rng.next() % 4 != 0)
    return code, line, active


def main():
    cases = [
        (['SAVE20', '', 'PHARMA5', 'SAVE@20'], ['restaurant', 'grocery', 'pharmacy', 'restaurant'],
         [True, True, True, True]),
        (['GROCERY15', 'ELECTRONICS_50', 'DISCOUNT10'], ['grocery', 'electronics', 'invalid'],
         [False, True, True]),
        (['R1', 'P1', 'G1', 'E1'], ['restaurant', 'pharmacy', 'grocery', 'electronics'],
         [True, True, True, True]),
        (['b', 'A', 'a', '_', '0', 'Z'], ['grocery', 'grocery', 'grocery', 'grocery', 'grocery', 'grocery'],
         [True, True, True, True, True, True]),
        (['AB', 'A', 'ABC', 'A_'], ['electronics', 'electronics', 'electronics', 'electronics'],
         [True, True, True, True]),
        (['X', 'X'], ['grocery', 'electronics'],
         [True, True]),
        (['A1', 'B2'], ['electronics', 'grocery'],
         [False, False]),
        (['', 'A B', 'A-B', 'A.B', 'A@', '-', 'OK1'], ['grocery', 'grocery', 'grocery', 'grocery', 'grocery', 'grocery', 'grocery'],
         [True, True, True, True, True, True, True]),
        (['C1', 'C2', 'C3', 'C4', 'C5', 'C6'], ['electronics ', 'Electronics', 'electronic', '', 'food', 'pharmacy'],
         [True, True, True, True, True, True]),
        (['___', '123', '_9a'], ['pharmacy', 'pharmacy', 'pharmacy'],
         [True, True, True]),
        ([], [],
         []),
        (['ONLY'], ['restaurant'],
         [True]),
        (['ONLY'], ['restaurant'],
         [False]),
        (['z9', 'A9', 'm9'], ['restaurant', 'restaurant', 'electronics'],
         [True, True, True]),
        (['SAVE20', 'save20', 'Save20'], ['grocery', 'grocery', 'grocery'],
         [True, True, True]),
        (['E2', 'E10', 'E1'], ['electronics', 'electronics', 'electronics'],
         [True, True, True]),
        (['G1', 'E1', 'G0', 'E0', 'P1', 'R1'], ['grocery', 'electronics', 'grocery', 'electronics', 'pharmacy', 'restaurant'],
         [True, True, False, True, True, False]),
        (['A'], ['invalid'],
         [True]),
        (['', 'A'], ['electronics', 'electronics'],
         [True, True]),
        (['long_code_0123456789', 'A'], ['restaurant', 'restaurant'],
         [True, True]),
    ]
    print(" ".join(
        "[" + ",".join(validate_coupons(*c)) + "]"
        for c in cases))
    big = 0
    for t in range(200):
        big = fold_result(
            big, validate_coupons(*big_case(t)))
    print(f"big case: checksum {big}")
    rng = Lcg(3606)
    check = 0
    for _ in range(1000):
        check = fold_result(
            check,
            validate_coupons(*random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
