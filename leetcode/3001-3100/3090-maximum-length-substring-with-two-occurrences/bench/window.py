# LeetCode #3090 bench -- the ★ arm's mirror: a sliding window with
# counts in a list of 26, shrunk while the new letter has three copies.


def maximum_length_substring(s):
    data = s.encode()
    counts = [0] * 26
    left = 0
    best = 0
    for right in range(len(data)):
        c = data[right] - 97
        counts[c] += 1
        while counts[c] > 2:
            counts[data[left] - 97] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


def main():
    count, size = 12, 1000000
    letters = "abcdefghijklmnopqrstuvwxyz"
    seed = 3090

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for i in range(count):
        # the alphabet's size grows with the string: 4 letters up to 26
        size_of = 4 + 2 * i
        cases.append("".join(letters[nr() % size_of] for _ in range(size)))
    check = 0
    for s in cases:
        check = (check * 31 + maximum_length_substring(s)) % 1000000007
    print(f"{count} strings of {size} letters: checksum {check}")


main()
