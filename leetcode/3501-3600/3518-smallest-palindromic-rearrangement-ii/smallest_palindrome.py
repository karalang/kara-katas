#!/usr/bin/env python3
# LeetCode #3518: Smallest Palindromic
# Rearrangement II -- Python mirror of the
# star arm: build the first half left to
# right, counting distinct permutations of
# the remaining half multiset (the
# multinomial product of binomials, each
# binomial multiplicative) capped at k + 1,
# keeping a letter when its count reaches
# the remaining rank and subtracting it
# otherwise.


def count_permutations(half, rem, cap):
    ways = 1
    left = rem
    for c in range(26):
        cnt = half[c]
        if cnt > 0:
            take = min(cnt, left - cnt)
            comb = 1
            for step in range(1, take + 1):
                comb = comb * (left - step + 1) // step
                if comb >= cap:
                    return cap
            ways = ways * comb
            if ways >= cap:
                return cap
            left -= cnt
    return ways


def smallest_palindrome(s, k):
    if k < 1:
        return ""
    freq = [0] * 26
    for ch in s:
        freq[ord(ch) - 97] += 1
    half = [0] * 26
    half_len = 0
    mid = -1
    odd = 0
    for c in range(26):
        half[c] = freq[c] // 2
        half_len += half[c]
        if freq[c] % 2 == 1:
            odd += 1
            mid = c
    if odd > 1:
        return ""
    cap = k + 1
    if count_permutations(half, half_len, cap) < k:
        return ""
    rank = k
    rem = half_len
    chosen = []
    for _pos in range(half_len):
        for c in range(26):
            if half[c] > 0:
                half[c] -= 1
                ways = count_permutations(
                    half, rem - 1, cap)
                if ways >= rank:
                    chosen.append(c)
                    break
                rank -= ways
                half[c] += 1
        rem -= 1
    letters = "abcdefghijklmnopqrstuvwxyz"
    out = [letters[c] for c in chosen]
    if mid >= 0:
        out.append(letters[mid])
    out.extend(letters[c] for c in reversed(chosen))
    return "".join(out)


def fold_answer(check, ans):
    folded = (check * 131 + len(ans) + 1) % 1000000007
    for ch in ans:
        folded = (folded * 131 + ord(ch)) % 1000000007
    return folded


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def build_palindrome(half, mid):
    letters = "abcdefghijklmnopqrstuvwxyz"
    out = [letters[c] for c in half]
    if mid >= 0:
        out.append(letters[mid])
    out.extend(letters[c] for c in reversed(half))
    return "".join(out)


def random_case(seed):
    seed, r = next_random(seed)
    half_len = r % 8
    half = []
    for _i in range(half_len):
        seed, r = next_random(seed)
        half.append(r % 3)
    seed, r = next_random(seed)
    mid_draw = r % 4
    mid = -1
    if mid_draw < 3:
        mid = mid_draw
    elif half_len == 0:
        mid = 0
    seed, r = next_random(seed)
    k = 1 + r % 12
    return seed, build_palindrome(half, mid), k


def big_case():
    seed = 1234567
    half = [0] * 40
    seed, r = next_random(seed)
    p = r % 40
    half[p] = 1
    seed, r = next_random(seed)
    q = r % 40
    while q == p:
        seed, r = next_random(seed)
        q = r % 40
    half[q] = 2
    return build_palindrome(half, 3), 1000


def main():
    cases = [
        ("abba", 2),
        ("aa", 2),
        ("bacab", 1),
        ("a", 1),
        ("a", 2),
        ("aa", 1),
        ("abba", 1),
        ("abba", 3),
        ("bacab", 2),
        ("aabbaa", 2),
        ("abcba", 2),
        ("aaaa", 1),
        ("zyz", 1),
        ("abccba", 6),
        ("abccba", 4),
        ("racecar", 1),
        ("racecar", 6),
        ("ab", 1),
    ]
    shown = [f"[{smallest_palindrome(s, k)}]"
             for s, k in cases]
    print(" ".join(shown))
    big_s, big_k = big_case()
    print(f"big case: checksum "
          f"{fold_answer(0, smallest_palindrome(big_s, big_k))}")
    # 1000 random cases from the LCG (seed
    # 3518), generated as in random_case.
    seed = 3518
    check = 0
    for _case in range(1000):
        seed, s, k = random_case(seed)
        check = fold_answer(
            check, smallest_palindrome(s, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
