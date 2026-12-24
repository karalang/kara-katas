#!/usr/bin/env python3
# LeetCode #3518 bench -- Python: the star
# arm (left-to-right rank walk over the
# half multiset, distinct-permutation
# counts capped at k + 1) on one length-
# 10000 palindrome -- 5000 half letters in
# a..z from the LCG (seed 3518), mirrored
# -- queried 300 times with k in
# 1..=1000000 drawn from the same LCG
# stream. Generation is inside the timed
# region; the 300 queries dominate it. The
# checksum folds in the last 64 bytes of
# each answer's first half, where the
# rank actually changes the answer (the
# prefix is the sorted half until the
# remaining permutations drop below k).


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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3518
    letters = "abcdefghijklmnopqrstuvwxyz"
    half = []
    for _i in range(5000):
        seed, r = next_random(seed)
        half.append(r % 26)
    s = "".join(letters[c] for c in half)
    s += "".join(letters[c] for c in reversed(half))
    check = 0
    for _q in range(300):
        seed, r = next_random(seed)
        k = 1 + r % 1000000
        ans = smallest_palindrome(s, k)
        if len(ans) == 0:
            check = (check * 131) % 1000000007
        else:
            for j in range(4936, 5000):
                check = (check * 131 + ord(ans[j])) \
                    % 1000000007
    print(f"300 queries: checksum {check}")


if __name__ == "__main__":
    main()
