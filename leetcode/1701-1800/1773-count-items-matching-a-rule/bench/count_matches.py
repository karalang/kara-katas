# LeetCode #1773: Count Items Matching a Rule -- the bench in Python,
# mirroring count_matches.kara: the rule's key picking a field's place and
# the matching items counted.


def count_matches(items, rule_key, rule_value):
    field = {"type": 0, "color": 1}.get(rule_key, 2)
    return sum(1 for item in items if item[field] == rule_value)


seed = 1773


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_word():
    n = 1 + next_random() % 3
    return "".join(chr(97 + next_random() % 3) for _ in range(n))


def main():
    items = []
    for _ in range(10000):
        kind = random_word()
        color = random_word()
        name = random_word()
        items.append([kind, color, name])
    keys = ["type", "color", "name"]
    check = 0
    for call in range(6000):
        field = (check + call) % 3
        value = items[(check + call * 7919) % 10000][field]
        check = (check * 31 + count_matches(items, keys[field], value)) % 1000000007
    print(f"6000 calls over 10000 items: checksum {check}")


main()
