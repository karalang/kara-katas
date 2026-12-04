# LeetCode #3330 -- the bench, in Python, the same as typed.kara: the word itself, and one more
# possible original for each letter equal to the one before it.


def possible_string_count(word):
    b = word.encode()
    count = 1
    for i in range(1, len(b)):
        if b[i] == b[i - 1]:
            count += 1
    return count


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_word(seed, n, top):
    letters = "abcdefghijklmnopqrstuvwxyz"
    return "".join(letters[next_random(seed) % top] for _ in range(n))


def main():
    # a text of 1000000 letters from the first 3, drawn at random, and every
    # word of 100 letters in it, the constraints' most, each copied out
    # and counted
    seed = [3330]
    text = random_word(seed, 1000000, 3)
    words = 0
    total = 0
    check = 0
    for i in range(len(text) - 99):
        count = possible_string_count(text[i:i + 100])
        words += 1
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"{words} words of 100 letters: sum {total}, checksum {check}")


main()
