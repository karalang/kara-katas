#!/usr/bin/env python3
# LeetCode #3406 bench -- Python: the star arm (the largest
# suffix by the two-pointer scan, cut to
# limit = n - num_friends + 1 letters) on 200 random words
# from the LCG: length 45000..50000 over the full alphabet,
# num_friends = n / 2, so the cut is about half the word.
# The checksum folds in the sum of each answer's bytes.


def answer_string(word, num_friends):
    n = len(word)
    if num_friends == 1:
        return word
    limit = n - num_friends + 1
    i, j, k = 0, 1, 0
    while j + k < n:
        if word[i + k] == word[j + k]:
            k += 1
        elif word[i + k] < word[j + k]:
            i = max(i + k + 1, j)
            j = i + 1
            k = 0
        else:
            j = j + k + 1
            k = 0
    return word[i:min(n, i + limit)]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3406
    check = 0
    for _ in range(200):
        seed, r = next_random(seed)
        n = 45000 + r % 5001
        letters = bytearray()
        for _t in range(n):
            seed, r = next_random(seed)
            letters.append(ord("a") + r % 26)
        ans = answer_string(bytes(letters), n // 2)
        check = (check * 131 + sum(ans)) % 1000000007
    print(f"200 random cases: checksum {check}")


if __name__ == "__main__":
    main()
