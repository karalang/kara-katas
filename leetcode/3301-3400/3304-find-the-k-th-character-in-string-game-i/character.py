# LeetCode #3304 -- Python mirror of character.kara: the character at
# 0-based index k - 1 has been shifted once for every 1 bit of k - 1,
# so the answer is 'a' moved on by that many letters.


def kth_character(k):
    shifts = bin(k - 1).count("1") % 26
    return chr(ord("a") + shifts)


def main():
    answers = [kth_character(k) for k in [5, 10, 1, 500]]
    print("[" + ", ".join(answers) + "]")
    check = 0
    counts = [0] * 26
    for k in range(1, 501):
        c = kth_character(k)
        check = (check * 31 + ord(c)) % 1000000007
        counts[ord(c) - ord("a")] += 1
    used = [f"{chr(97 + i)}={counts[i]}" for i in range(26) if counts[i] > 0]
    print(f"k from 1 to 500: checksum {check}, {' '.join(used)}")


main()
