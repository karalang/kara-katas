# Bench for LeetCode #3713: the star arm
# on 120 cases generated in the loop, each a
# 320-character string over 'a'..'f' from
# the LCG seeded 3713 (state = (state *
# 1103515245 + 12345) % 2147483648, draw =
# state / 65536), continuing across cases.
# Each case expands from every left edge
# keeping frequencies, distinct count and
# maximum frequency; generation is inside
# the timed region for every
# implementation. The sink folds each
# answer with fold(check, ans) =
# (check * 131 + ans) % 1000000007 and
# prints "120 cases: checksum N".



def longest_balanced(s):
    n = len(s)
    best = 0
    for i in range(n):
        freq = [0] * 26
        distinct = 0
        max_freq = 0
        for j in range(i, n):
            c = ord(s[j]) - 97
            if freq[c] == 0:
                distinct += 1
            freq[c] += 1
            if freq[c] > max_freq:
                max_freq = freq[c]
            length = j - i + 1
            if (max_freq * distinct == length
                    and length > best):
                best = length
    return best


def main():
    letters = "abcdefghijklmnopqrstuvwxyz"
    seed = 3713
    check = 0
    for _ in range(120):
        chars = []
        for _ in range(320):
            seed = (seed * 1103515245 + 12345) % 2147483648
            chars.append(letters[seed // 65536 % 6])
        check = (check * 131
                 + longest_balanced("".join(chars))) % 1000000007
    print(f"120 cases: checksum {check}")


if __name__ == "__main__":
    main()
