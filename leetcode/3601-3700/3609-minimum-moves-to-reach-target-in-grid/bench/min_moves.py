#!/usr/bin/env python3
# Bench for LeetCode #3609: the
# star arm on 100000 queries
# generated in the loop from the
# LCG seeded 3609 -- state =
# (state * 1103515245 + 12345) %
# 2147483648, draw = state //
# 65536 -- continuing across
# queries. Even queries are
# reachable by construction: a
# start with coordinates uniform
# in 0..999 (a (0, 0) start
# nudged to (0, 1)), then 24
# forward moves whose directions
# are the bits of two draws, a
# move skipped when it would pass
# 1000000000. Odd queries are
# random boxes: each coordinate
# is (draw * 32768 + draw) %
# 1000000000, the start the
# smaller and the target the
# larger of two such values per
# axis. Generation is inside the
# timed region for every
# implementation. The sink folds
# every answer as check =
# (check * 131 + ans + 1) %
# 1000000007 and prints "100000
# cases: checksum N".


def star_batch(v, other, sv, capped):
    k = (v & -v).bit_length() - 1
    phase = 0
    t = v
    while t >= 2 * other:
        t //= 2
        phase += 1
    if phase < k:
        k = phase
    if capped and sv > 0:
        cap = 0
        u = v
        while u // 2 >= sv:
            u //= 2
            cap += 1
        if cap < k:
            k = cap
    return k


def star_reverse(sx, sy, x, y):
    moves = 0
    while True:
        if x == sx and y == sy:
            return moves
        if x < sx or y < sy:
            return -1
        if x == y:
            best = -1
            for bx, by in ((x, 0), (0, x)):
                r = star_reverse(sx, sy,
                                 bx, by)
                if r >= 0 and (best < 0
                               or moves + 1 + r
                               < best):
                    best = moves + 1 + r
            return best
        if x > y:
            if y == 0:
                if sx == 0 or x % sx != 0:
                    return -1
                q = x // sx
                k = 0
                while q % 2 == 0:
                    q //= 2
                    k += 1
                if q != 1:
                    return -1
                return moves + k
            if x < 2 * y:
                x -= y
                moves += 1
                continue
            k = star_batch(x, y, sx,
                           y == sy)
            if k == 0:
                return -1
            x >>= k
            moves += k
        else:
            if x == 0:
                if sy == 0 or y % sy != 0:
                    return -1
                q = y // sy
                k = 0
                while q % 2 == 0:
                    q //= 2
                    k += 1
                if q != 1:
                    return -1
                return moves + k
            if y < 2 * x:
                y -= x
                moves += 1
                continue
            k = star_batch(y, x, sy,
                           x == sx)
            if k == 0:
                return -1
            y >>= k
            moves += k


def min_moves(sx, sy, tx, ty):
    if sx == tx and sy == ty:
        return 0
    if sx == 0 and sy == 0:
        return -1
    return star_reverse(sx, sy, tx, ty)


def main():
    state = 3609
    check = 0
    for i in range(100000):
        if i % 2 == 0:
            state = (state * 1103515245
                     + 12345) % 2147483648
            sx = (state // 65536) % 1000
            state = (state * 1103515245
                     + 12345) % 2147483648
            sy = (state // 65536) % 1000
            if sx == 0 and sy == 0:
                sy = 1
            x, y = sx, sy
            state = (state * 1103515245
                     + 12345) % 2147483648
            bits1 = state // 65536
            state = (state * 1103515245
                     + 12345) % 2147483648
            bits2 = state // 65536
            for j in range(24):
                if j < 15:
                    bit = (bits1 >> j) % 2
                else:
                    bit = (bits2
                           >> (j - 15)) % 2
                m = max(x, y)
                if bit == 0:
                    if x + m <= 1000000000:
                        x += m
                elif y + m <= 1000000000:
                    y += m
            ans = min_moves(sx, sy, x, y)
        else:
            coords = []
            for _ in range(4):
                state = (state * 1103515245
                         + 12345) \
                    % 2147483648
                hi = state // 65536
                state = (state * 1103515245
                         + 12345) \
                    % 2147483648
                lo = state // 65536
                coords.append(
                    (hi * 32768 + lo)
                    % 1000000000)
            a, b, c, d = coords
            ans = min_moves(min(a, b),
                            min(c, d),
                            max(a, b),
                            max(c, d))
        check = (check * 131 + ans + 1) \
            % 1000000007
    print(f"100000 cases: checksum {check}")


if __name__ == "__main__":
    main()
