# LeetCode #1896: Minimum Cost to Change the Final Value of Expression --
# the ★ arm in Python


def combine(v1, c1, op, v2, c2):
    if op == "&":
        if v1 == 1 and v2 == 1:
            return 1, min(c1, c2)
        if v1 == 0 and v2 == 0:
            return 0, min(c1, c2) + 1
        return 0, 1
    if v1 == 0 and v2 == 0:
        return 0, min(c1, c2)
    if v1 == 1 and v2 == 1:
        return 1, min(c1, c2) + 1
    return 1, 1


def min_operations_to_flip(expression):
    vals = [-1]
    costs = [0]
    ops = [" "]
    for b in expression:
        if b == "(":
            vals.append(-1)
            costs.append(0)
            ops.append(" ")
            continue
        if b in "&|":
            ops[-1] = b
            continue
        if b == ")":
            ops.pop()
            v, c = vals.pop(), costs.pop()
        else:
            v, c = (1 if b == "1" else 0), 1
        if vals[-1] < 0:
            vals[-1], costs[-1] = v, c
        else:
            vals[-1], costs[-1] = combine(vals[-1], costs[-1], ops[-1], v, c)
    return costs[0]


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_expression(n):
    if n == 1:
        return "0" if next_random() % 2 == 0 else "1"
    left = 1 + next_random() % (n - 1)
    a = random_expression(left)
    b = random_expression(n - left)
    op = "&" if next_random() % 2 == 0 else "|"
    if n - left > 1:
        b = f"({b})"
    return f"{a}{op}{b}"


def main():
    global seed
    print(f"{min_operations_to_flip('1&(0|1)')} {min_operations_to_flip('(0&0)&(0&0&0)')} {min_operations_to_flip('(0|(1|0&1))')}")
    print(" ".join(str(min_operations_to_flip(e)) for e in ["1", "0", "(1)", "1|1", "1&1", "0&1", "((((0))))", "1|1&0"]))
    ones = "&".join("1" for _ in range(50000))
    deep = "(" * 33333 + "0" + ")" * 33333
    pairs = "&".join("(1|0)" for _ in range(12500))
    print(f"the most: {min_operations_to_flip(ones)} {min_operations_to_flip(deep)} {min_operations_to_flip(pairs)}")
    seed = 1896
    one = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 8
        k = min_operations_to_flip(random_expression(n))
        if k == 1:
            one += 1
        check = (check * 31 + k) % 1000000007
    print(f"3000 random cases: {one} needing one flip, checksum {check}")


if __name__ == "__main__":
    main()
