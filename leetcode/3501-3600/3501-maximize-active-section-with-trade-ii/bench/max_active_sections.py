#!/usr/bin/env python3
# LeetCode #3501 bench -- Python: the star arm
# (zero groups plus a sparse table over adjacent
# pair sums; edge pairs scored with clipped
# lengths, interior pairs by O(1) range-max) on
# 50 random cases of length 10000 with 10000
# random queries each, from the LCG (seed 3501:
# bits first, then l/r per query, stored as flat
# l, r pairs). Generation is inside the timed
# region. The checksum folds in every answer.


def max_active_sections(s, queries):
    n = len(s)
    ones = 0
    starts = []
    lens = []
    gid = [-1] * n
    for i, ch in enumerate(s):
        if ch == 49:  # '1'
            ones += 1
        elif i > 0 and s[i - 1] == 48:  # '0'
            lens[-1] += 1
        else:
            starts.append(i)
            lens.append(1)
        gid[i] = len(starts) - 1
    m = len(starts)
    logs = [0] * (m + 1)
    for i in range(2, m + 1):
        logs[i] = logs[i // 2] + 1
    st = []
    if m >= 2:
        st.append([lens[p] + lens[p + 1] for p in range(m - 1)])
        k = 1
        while (1 << k) <= m - 1:
            half = 1 << (k - 1)
            prev = st[k - 1]
            st.append(
                [
                    max(prev[p], prev[p + half])
                    for p in range(m - (1 << k))
                ]
                + [0] * ((1 << k) - 1)
            )
            k += 1
    check = 0
    for qi in range(0, len(queries), 2):
        l, r = queries[qi], queries[qi + 1]
        gl = gid[l] if s[l] == 48 else gid[l] + 1
        gr = gid[r]
        answer = ones
        if gr - gl >= 1:
            left_len = (
                starts[gl] + lens[gl] - l
                if s[l] == 48
                else lens[gl]
            )
            right_len = (
                r - starts[gr] + 1 if s[r] == 48 else lens[gr]
            )
            gain = left_len + (
                right_len if gr == gl + 1 else lens[gl + 1]
            )
            if gr - 1 > gl:
                gain = max(gain, lens[gr - 1] + right_len)
            lo, hi = gl + 1, gr - 2
            if lo <= hi:
                k = logs[hi - lo + 1]
                gain = max(
                    gain, st[k][lo], st[k][hi - (1 << k) + 1]
                )
            answer = ones + gain
        check = (check * 131 + answer) % 1000000007
    return check


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3501
    check = 0
    for _case in range(50):
        s = bytearray()
        for _i in range(10000):
            seed, r = next_random(seed)
            s.append(48 if r % 2 == 0 else 49)
        queries = []
        for _q in range(10000):
            seed, r = next_random(seed)
            l = r % 10000
            seed, r = next_random(seed)
            queries.append(l)
            queries.append(l + r % (10000 - l))
        check = (
            check * 131 + max_active_sections(s, queries)
        ) % 1000000007
    print(f"50 random cases: checksum {check}")


if __name__ == "__main__":
    main()
