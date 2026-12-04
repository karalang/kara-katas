# LeetCode #1773: Count Items Matching a Rule -- a Python mirror of the ★
# arm: the rule's key picks a field's place, and the items whose field
# there equals the value are counted.


def count_matches(items, rule_key, rule_value):
    field = {"type": 0, "color": 1}.get(rule_key, 2)
    return sum(1 for item in items if item[field] == rule_value)


# ---- test harness ---------------------------------------------------------

seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


# a word of 1 to `longest` letters from the first `letters` of the alphabet
def random_word(longest, letters):
    n = 1 + next_random() % longest
    return "".join(chr(97 + next_random() % letters) for _ in range(n))


def random_items(n, longest, letters):
    items = []
    for _ in range(n):
        kind = random_word(longest, letters)
        color = random_word(longest, letters)
        name = random_word(longest, letters)
        items.append([kind, color, name])
    return items


def main():
    global seed
    # LeetCode's two examples
    items = [["phone", "blue", "pixel"], ["computer", "silver", "lenovo"], ["phone", "gold", "iphone"]]
    shop = [["phone", "blue", "pixel"], ["computer", "silver", "phone"], ["phone", "gold", "iphone"]]
    print(f"{count_matches(items, 'color', 'silver')} {count_matches(shop, 'type', 'phone')}")
    # the edges
    one = [["a", "b", "c"]]
    same = [["x", "x", "x"], ["x", "x", "x"]]
    print(f"{count_matches(one, 'name', 'c')} {count_matches(one, 'type', 'b')} {count_matches(shop, 'name', 'phone')} {count_matches(shop, 'color', 'phone')} {count_matches(same, 'color', 'x')}")
    # the constraints' most
    seed = 1773
    long = random_items(10000, 10, 26)
    short = random_items(10000, 2, 2)
    print(f"the most: {count_matches(long, 'type', long[0][0])} {count_matches(short, 'type', 'a')} {count_matches(short, 'color', 'ab')} {count_matches(short, 'name', 'bb')}")
    # 3000 random cases
    keys = ["type", "color", "name"]
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 20
        letters = 1 + next_random() % 4
        items = random_items(n, 3, letters)
        key = keys[next_random() % 3]
        value = random_word(3, letters)
        check = (check * 31 + count_matches(items, key, value)) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
