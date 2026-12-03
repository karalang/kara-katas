# LeetCode #3270 -- Python mirror of key.kara: for each of the four
# places, the smallest of the three numbers' digits at that place.


def generate_key(num1, num2, num3):
    key = 0
    place = 1
    for _ in range(4):
        digit = min(num1 // place % 10, num2 // place % 10, num3 // place % 10)
        key += digit * place
        place *= 10
    return key


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    keys = [
        generate_key(1, 10, 1000),
        generate_key(987, 879, 798),
        generate_key(1, 2, 3),
        generate_key(1234, 5678, 9),
        generate_key(9999, 9999, 9999),
        generate_key(9099, 9909, 9990),
    ]
    print("[" + ", ".join(str(k) for k in keys) + "]")
    picks = [1, 9, 10, 99, 100, 909, 1000, 9090, 9999]
    check = 0
    total = 0
    for a in picks:
        for b in picks:
            for c in picks:
                key = generate_key(a, b, c)
                total += key
                check = (check * 31 + key) % 1000000007
    print(f"729 triples: key sum {total}, checksum {check}")
    seed = [3270]
    check = 0
    total = 0
    for _ in range(200000):
        a = 1 + next_random(seed) % 9999
        b = 1 + next_random(seed) % 9999
        c = 1 + next_random(seed) % 9999
        key = generate_key(a, b, c)
        total += key
        check = (check * 31 + key) % 1000000007
    print(f"200000 random triples: key sum {total}, checksum {check}")


main()
