# LeetCode #3304 -- the bench, in Python, the same as character.kara: the
# character at 0-based index k - 1 has been shifted once for every 1 bit
# of k - 1, so the answer is 'a' moved on by that many letters.


def kth_character(k):
    shifts = bin(k - 1).count("1") % 26
    return chr(ord("a") + shifts)


def main():
    # every k from 1 to 500, the constraints' range, 36000 times over
    check = 0
    for _ in range(36000):
        for k in range(1, 501):
            check = (check * 31 + ord(kth_character(k))) % 1000000007
    print(f"36000 rounds of k from 1 to 500: checksum {check}")


main()
