/*
 * Bench for LeetCode #3609: the
 * star arm on 100000 queries
 * generated in the loop from the
 * LCG seeded 3609 -- state =
 * (state * 1103515245 + 12345) %
 * 2147483648, draw = state /
 * 65536 -- continuing across
 * queries. Even queries are
 * reachable by construction: a
 * start with coordinates uniform
 * in 0..999 (a (0, 0) start
 * nudged to (0, 1)), then 24
 * forward moves whose directions
 * are the bits of two draws, a
 * move skipped when it would pass
 * 1000000000. Odd queries are
 * random boxes: each coordinate
 * is (draw * 32768 + draw) %
 * 1000000000, the start the
 * smaller and the target the
 * larger of two such values per
 * axis. Generation is inside the
 * timed region for every
 * implementation. The sink folds
 * every answer as check =
 * (check * 131 + ans + 1) %
 * 1000000007 and prints "100000
 * cases: checksum N".
 */

#include <stdio.h>
#include <stdint.h>

typedef int64_t i64;

static i64 imax(i64 a, i64 b) {
    return a > b ? a : b;
}

static i64 imin(i64 a, i64 b) {
    return a < b ? a : b;
}

static i64 star_batch(i64 v, i64 other,
        i64 sv, int capped) {
    i64 k = __builtin_ctzll(
        (unsigned long long)v);
    i64 phase = 0;
    i64 t = v;
    while (t >= 2 * other) {
        t /= 2;
        phase += 1;
    }
    if (phase < k) {
        k = phase;
    }
    if (capped && sv > 0) {
        i64 cap = 0;
        i64 u = v;
        while (u / 2 >= sv) {
            u /= 2;
            cap += 1;
        }
        if (cap < k) {
            k = cap;
        }
    }
    return k;
}

static i64 star_reverse(i64 sx, i64 sy,
        i64 x, i64 y) {
    i64 moves = 0;
    for (;;) {
        if (x == sx && y == sy) {
            return moves;
        }
        if (x < sx || y < sy) {
            return -1;
        }
        if (x == y) {
            i64 a = star_reverse(sx, sy,
                x, 0);
            i64 b = star_reverse(sx, sy,
                0, x);
            i64 best = -1;
            if (a >= 0) {
                best = moves + 1 + a;
            }
            if (b >= 0 && (best < 0
                    || moves + 1 + b
                        < best)) {
                best = moves + 1 + b;
            }
            return best;
        }
        if (x > y) {
            if (y == 0) {
                if (sx == 0
                        || x % sx != 0) {
                    return -1;
                }
                i64 q = x / sx;
                i64 k = 0;
                while (q % 2 == 0) {
                    q /= 2;
                    k += 1;
                }
                if (q != 1) {
                    return -1;
                }
                return moves + k;
            }
            if (x < 2 * y) {
                x -= y;
                moves += 1;
                continue;
            }
            i64 k = star_batch(x, y, sx,
                y == sy);
            if (k == 0) {
                return -1;
            }
            x >>= k;
            moves += k;
        } else {
            if (x == 0) {
                if (sy == 0
                        || y % sy != 0) {
                    return -1;
                }
                i64 q = y / sy;
                i64 k = 0;
                while (q % 2 == 0) {
                    q /= 2;
                    k += 1;
                }
                if (q != 1) {
                    return -1;
                }
                return moves + k;
            }
            if (y < 2 * x) {
                y -= x;
                moves += 1;
                continue;
            }
            i64 k = star_batch(y, x, sy,
                x == sx);
            if (k == 0) {
                return -1;
            }
            y >>= k;
            moves += k;
        }
    }
}

static i64 min_moves(i64 sx, i64 sy,
        i64 tx, i64 ty) {
    if (sx == tx && sy == ty) {
        return 0;
    }
    if (sx == 0 && sy == 0) {
        return -1;
    }
    return star_reverse(sx, sy, tx, ty);
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

static i64 draw_coord(i64 *state) {
    i64 hi = next_random(state);
    i64 lo = next_random(state);
    return (hi * 32768 + lo) % 1000000000;
}

int main(void) {
    i64 state = 3609;
    i64 check = 0;
    for (i64 i = 0; i < 100000; i++) {
        i64 ans;
        if (i % 2 == 0) {
            i64 sx = next_random(&state)
                % 1000;
            i64 sy = next_random(&state)
                % 1000;
            if (sx == 0 && sy == 0) {
                sy = 1;
            }
            i64 x = sx;
            i64 y = sy;
            i64 bits1 = next_random(&state);
            i64 bits2 = next_random(&state);
            for (i64 j = 0; j < 24; j++) {
                i64 bit = j < 15
                    ? (bits1 >> j) % 2
                    : (bits2 >> (j - 15)) % 2;
                i64 m = imax(x, y);
                if (bit == 0) {
                    if (x + m
                            <= 1000000000) {
                        x += m;
                    }
                } else if (y + m
                        <= 1000000000) {
                    y += m;
                }
            }
            ans = min_moves(sx, sy, x, y);
        } else {
            i64 a = draw_coord(&state);
            i64 b = draw_coord(&state);
            i64 c = draw_coord(&state);
            i64 d = draw_coord(&state);
            ans = min_moves(imin(a, b),
                imin(c, d), imax(a, b),
                imax(c, d));
        }
        check = (check * 131 + ans + 1)
            % 1000000007;
    }
    printf("100000 cases: checksum %lld\n",
        (long long)check);
    return 0;
}
