#!/usr/bin/env python3
# LeetCode #1868: Product of Two Run-Length Encoded Arrays -- Python
# mirror of the star arm: two pointers over both encodings, merging
# equal adjacent products.

def rle_product(encoded1, encoded2):
    out = []
    i = j = 0
    rem1, rem2 = encoded1[0][1], encoded2[0][1]
    while i < len(encoded1) and j < len(encoded2):
        take = min(rem1, rem2)
        prod = encoded1[i][0] * encoded2[j][0]
        if out and out[-1][0] == prod:
            out[-1][1] += take
        else:
            out.append([prod, take])
        rem1 -= take
        rem2 -= take
        if rem1 == 0:
            i += 1
            if i < len(encoded1):
                rem1 = encoded1[i][1]
        if rem2 == 0:
            j += 1
            if j < len(encoded2):
                rem2 = encoded2[j][1]
    return out


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536

def show(ans):
    return "[" + ",".join(f"[{p[0]},{p[1]}]" for p in ans) + "]"


def encode(expanded):
    out = []
    for v in expanded:
        if out and out[-1][0] == v:
            out[-1][1] += 1
        else:
            out.append([v, 1])
    return out


def drawn(n, seed):
    vals = []
    for _ in range(n):
        seed, r = next_random(seed)
        vals.append(1 + r % 4)
    return vals, seed


def fold_into(check, ans):
    check = (check * 131 + len(ans)) % 1000000007
    for p in ans:
        check = (check * 131 + p[0]) % 1000000007
        check = (check * 131 + p[1]) % 1000000007
    return check


def main():
    shown = [
        show(rle_product([[1, 3], [2, 3]], [[6, 3], [3, 3]])),
        show(rle_product([[1, 3], [2, 1], [3, 2]], [[2, 3], [3, 3]])),
        show(rle_product([[1, 1]], [[1, 1]])),
        show(rle_product([[2, 2], [3, 1]], [[3, 1], [2, 2]])),
        show(rle_product([[1, 2], [2, 2]], [[3, 4]])),
        show(rle_product([[5, 3]], [[1, 1], [2, 2]])),
    ]
    print(" ".join(shown))
    seed = 1868
    big_a, seed = drawn(100000, seed)
    big_b, seed = drawn(100000, seed)
    big = rle_product(encode(big_a), encode(big_b))
    print(f"100000-length arrays: {len(big)} pairs, checksum {fold_into(0, big)}")
    check = 0
    total = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 30
        a, seed = drawn(n, seed)
        b, seed = drawn(n, seed)
        got = rle_product(encode(a), encode(b))
        total += len(got)
        check = fold_into(check, got)
    print(f"2000 random cases: {total} pairs in all, checksum {check}")


if __name__ == "__main__":
    main()
