# LeetCode #2951: Find the Peaks -- bench mirror of peaks.kara (★):
# every inner index checked against its two neighbours.


def find_peaks(mountain):
    peaks = []
    for i in range(1, len(mountain) - 1):
        if mountain[i] > mountain[i - 1] and mountain[i] > mountain[i + 1]:
            peaks.append(i)
    return peaks


seed = 2951


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count = 100000
    rounds = 5
    cases = [[1 + next_random() % 100 for _ in range(100)] for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for mountain in cases:
            peaks = find_peaks(mountain)
            check = (check * 31 + len(peaks) + rnd) % 1000000007
            if peaks:
                check = (check * 31 + peaks[-1]) % 1000000007
    print(f"{count} ranges of 100 heights, {rounds} rounds: checksum {check}")


main()
