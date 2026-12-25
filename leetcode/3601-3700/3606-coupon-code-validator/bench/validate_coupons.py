#!/usr/bin/env python3
# Bench for LeetCode #3606: the star
# arm on 16 cases generated in the
# loop. Each case has n = 20000
# coupons drawn from the LCG seeded
# 3606 -- state = (state * 1103515245
# + 12345) % 2147483648, draw = state
# / 65536 -- continuing across cases.
# Per coupon: code length 4 + draw %
# 9, then that many characters from
# the 64-char alphabet A-Za-z0-9_@ (so
# about one code in eight contains '@'
# and is invalid), business line
# options[draw % 6] over the four
# valid lines plus "invalid" and
# "Electronics", and active exactly
# when draw % 4 != 0. Generation is
# inside the timed region for every
# implementation. The sink folds each
# result as in the harness -- result
# length, then per code its length and
# char codes, fold(check, v) = (check
# * 131 + v) % 1000000007 -- and
# prints "16 cases: checksum N".

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_@"
OPTIONS = ["electronics", "grocery",
           "pharmacy", "restaurant",
           "invalid", "Electronics"]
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


def main():
    state = 3606
    check = 0
    for _case in range(16):
        code, line, active = [], [], []
        for _i in range(20000):
            state = (state * 1103515245 + 12345) \
                % 2147483648
            length = 4 + (state // 65536) % 9
            chars = []
            for _j in range(length):
                state = (state * 1103515245
                         + 12345) % 2147483648
                chars.append(ALPHABET[
                    (state // 65536) % 64])
            code.append("".join(chars))
            state = (state * 1103515245 + 12345) \
                % 2147483648
            line.append(OPTIONS[
                (state // 65536) % 6])
            state = (state * 1103515245 + 12345) \
                % 2147483648
            active.append(
                (state // 65536) % 4 != 0)
        ans = validate_coupons(code, line, active)
        check = (check * 131 + len(ans)) \
            % 1000000007
        for c in ans:
            check = (check * 131 + len(c)) \
                % 1000000007
            for ch in c:
                check = (check * 131 + ord(ch)) \
                    % 1000000007
    print(f"16 cases: checksum {check}")


if __name__ == "__main__":
    main()
