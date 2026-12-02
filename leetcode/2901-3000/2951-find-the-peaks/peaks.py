# LeetCode #2951: Find the Peaks -- mirror of peaks.kara (★): every
# inner index checked against its two neighbours.


def find_peaks(mountain):
    return [i for i in range(1, len(mountain) - 1) if mountain[i] > mountain[i - 1] and mountain[i] > mountain[i + 1]]


seed = 2951


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def fmt(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    print(f"{fmt(find_peaks([2, 4, 4]))} {fmt(find_peaks([1, 4, 3, 8, 5]))}")
    zigzag = [1 + i % 2 for i in range(100)]
    flat = [7] * 100
    print(f"{len(find_peaks(zigzag))} {len(find_peaks(flat))}")
    found = 0
    check = 0
    for _ in range(20000):
        n = 3 + next_random() % 98
        top = [3, 10, 100][next_random() % 3]
        mountain = [1 + next_random() % top for _ in range(n)]
        peaks = find_peaks(mountain)
        found += len(peaks)
        for p in peaks:
            check = (check * 31 + p) % 1000000007
        check = (check * 31 + len(peaks)) % 1000000007
    print(f"20000 random ranges: {found} peaks, checksum {check}")


main()
