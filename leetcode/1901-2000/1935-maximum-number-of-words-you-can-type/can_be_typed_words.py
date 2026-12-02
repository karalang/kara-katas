# LeetCode #1935: Maximum Number of Words You Can Type -- the ★ arm in
# Python


def can_be_typed_words(text, broken_letters):
    broken = set(broken_letters)
    return sum(1 for w in text.split(" ") if not any(c in broken for c in w))


seed = 1935


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_text(most, longest, m):
    words = []
    length = 0
    while True:
        room = most if length == 0 else most - length - 1
        if room < 1:
            break
        n = min(1 + next_random() % longest, room)
        w = "".join(chr(ord("a") + next_random() % m) for _ in range(n))
        length += n if length == 0 else n + 1
        words.append(w)
    return " ".join(words)


def random_broken(k):
    letters = [chr(ord("a") + i) for i in range(26)]
    for i in range(25, 0, -1):
        j = next_random() % (i + 1)
        letters[i], letters[j] = letters[j], letters[i]
    return "".join(letters[:k])


print(can_be_typed_words("hello world", "ad"), can_be_typed_words("leet code", "lt"), can_be_typed_words("leet code", "e"))
print(can_be_typed_words("a", ""), can_be_typed_words("a", "a"), can_be_typed_words("the quick brown fox", "abcdefghijklmnopqrstuvwxyz"), can_be_typed_words("a b c", "b"), can_be_typed_words("jumps over the lazy dog", "ikm"))
long = random_text(10000, 5, 26)
line = [f"{len(long)} letters and spaces:"]
for k in [1, 5, 13]:
    broken = random_broken(k)
    line.append(str(can_be_typed_words(long, broken)))
print(" ".join(line))
check = 0
for _ in range(3000):
    most = 1 + next_random() % 40
    longest = 1 + next_random() % 6
    m = 2 + next_random() % 7
    text = random_text(most, longest, m)
    broken = random_broken(next_random() % 9)
    check = (check * 31 + can_be_typed_words(text, broken) + 1) % 1000000007
print(f"3000 random cases: checksum {check}")
