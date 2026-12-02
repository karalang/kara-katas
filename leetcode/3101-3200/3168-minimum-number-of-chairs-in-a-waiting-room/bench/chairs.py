# Mirror of chairs.kara's bench (the ★ arm).


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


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
    seed = [3168]
    strings = []
    for t in range(200000):
        leave = t % 100
        s = []
        inside = 0
        for _ in range(50):
            if inside > 0 and next_random(seed) % 100 < leave:
                s.append('L')
                inside -= 1
            else:
                s.append('E')
                inside += 1
        strings.append("".join(s))
    total = 0
    check = 0
    for _ in range(4):
        for s in strings:
            chairs = minimum_chairs(s)
            total += chairs
            check = (check * 31 + chairs) % 1000000007
    print(f"200000 strings of 50 events, 4 rounds: {total} chairs, checksum {check}")


main()
