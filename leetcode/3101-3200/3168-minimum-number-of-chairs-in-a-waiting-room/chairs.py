# Mirror of chairs.kara (the ★ arm): the people inside counted up and
# down, and the most there ever are kept.


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def draw(n, leave, seed):
    s = []
    inside = 0
    for _ in range(n):
        if inside > 0 and next_random(seed) % 100 < leave:
            s.append('L')
            inside -= 1
        else:
            s.append('E')
            inside += 1
    return "".join(s)


def minimum_chairs(s):
    inside = 0
    most = 0
    for c in s:
        if c == 'E':
            inside += 1
            most = max(most, inside)
        else:
            inside -= 1
    return most


def main():
    examples = ["EEEEEEE", "ELELEEL", "ELEELEELLL", "E", "EL" * 25]
    print("[" + ", ".join(str(minimum_chairs(s)) for s in examples) + "]")
    seed = [3168]
    total = 0
    check = 0
    for _ in range(50000):
        n = 1 + next_random(seed) % 50
        leave = next_random(seed) % 100
        chairs = minimum_chairs(draw(n, leave, seed))
        total += chairs
        check = (check * 31 + chairs) % 1000000007
    print(f"50000 random strings: {total} chairs, checksum {check}")


main()
