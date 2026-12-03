# LeetCode #3270 -- the bench, in Python, the same as key.kara: for each of the four
# places, the smallest of the three numbers' digits at that place.


def generate_key(num1, num2, num3):
    key = 0
    place = 1
    for _ in range(4):
        digit = min(num1 // place % 10, num2 // place % 10, num3 // place % 10)
        key += digit * place
        place *= 10
    return key


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 2000000 random triples from 1 to 9999, the constraints' range, all
    # drawn before any is answered
    seed = [3270]
    triples = []
    for _ in range(2000000):
        a = 1 + next_random(seed) % 9999
        b = 1 + next_random(seed) % 9999
        c = 1 + next_random(seed) % 9999
        triples.append((a, b, c))
    total = 0
    check = 0
    for a, b, c in triples:
        key = generate_key(a, b, c)
        total += key
        check = (check * 31 + key) % 1000000007
    print(f"2000000 random triples: key sum {total}, checksum {check}")


main()
