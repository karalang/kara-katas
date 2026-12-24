#!/usr/bin/env python3
# LeetCode #1868 bench -- Python: the star arm (two pointers over both
# encodings) on 100 rounds of 20000 pairs of frequency 5 against
# 25000 pairs of frequency 4, values 1 to 100 from the LCG.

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


def main():
    seed = 1868
    check = 0
    for _ in range(100):
        enc1 = []
        for _ in range(20000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            enc1.append([1 + (seed // 65536) % 100, 5])
        enc2 = []
        for _ in range(25000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            enc2.append([1 + (seed // 65536) % 100, 4])
        got = rle_product(enc1, enc2)
        check = (check * 131 + len(got)) % 1000000007
        for p in got:
            check = (check * 131 + p[0]) % 1000000007
            check = (check * 131 + p[1]) % 1000000007
    print(f"100 rounds of 20000x25000 pairs: checksum {check}")


if __name__ == "__main__":
    main()
