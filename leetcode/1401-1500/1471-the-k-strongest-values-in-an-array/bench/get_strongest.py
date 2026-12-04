def get_strongest(arr, k):
    s = sorted(arr)
    m = s[(len(s) - 1) // 2]
    lo, hi = 0, len(s) - 1
    out = []
    while len(out) < k:
        if m - s[lo] > s[hi] - m:
            out.append(s[lo])
            lo += 1
        else:
            out.append(s[hi])
            hi -= 1
    return out


seed = 1471


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    arrays = [[next_random() % 200001 - 100000 for _ in range(10000)] for _ in range(100)]
    check = 0
    for pass_ in range(20):
        for p in range(100):
            i = check % 10000
            arrays[p][i] = check // 7 % 200001 - 100000
            got = get_strongest(arrays[p], 5000)
            s = 0
            for x in got:
                v = x + 200000
                s += v * v
            check = (check * 31 + s % 1000000007 + pass_) % 1000000007
    print(f"20 passes over 100 arrays of 10^4 values: checksum {check}")


main()
