// Bench for LeetCode #3609: the
// star arm on 100000 queries
// generated in the loop from the
// LCG seeded 3609 -- state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state /
// 65536 -- continuing across
// queries. Even queries are
// reachable by construction: a
// start with coordinates uniform
// in 0..999 (a (0, 0) start
// nudged to (0, 1)), then 24
// forward moves whose directions
// are the bits of two draws, a
// move skipped when it would pass
// 1000000000. Odd queries are
// random boxes: each coordinate
// is (draw * 32768 + draw) %
// 1000000000, the start the
// smaller and the target the
// larger of two such values per
// axis. Generation is inside the
// timed region for every
// implementation. The sink folds
// every answer as check =
// (check * 131 + ans + 1) %
// 1000000007 and prints "100000
// cases: checksum N".

fn star_batch(v: i64, other: i64,
        sv: i64, capped: bool) -> i64 {
    let mut k = v.trailing_zeros() as i64;
    let mut phase: i64 = 0;
    let mut t = v;
    while t >= 2 * other {
        t /= 2;
        phase += 1;
    }
    if phase < k {
        k = phase;
    }
    if capped && sv > 0 {
        let mut cap: i64 = 0;
        let mut u = v;
        while u / 2 >= sv {
            u /= 2;
            cap += 1;
        }
        if cap < k {
            k = cap;
        }
    }
    k
}

fn star_reverse(sx: i64, sy: i64,
        x0: i64, y0: i64) -> i64 {
    let mut x = x0;
    let mut y = y0;
    let mut moves: i64 = 0;
    loop {
        if x == sx && y == sy {
            return moves;
        }
        if x < sx || y < sy {
            return -1;
        }
        if x == y {
            let a = star_reverse(sx, sy,
                x, 0);
            let b = star_reverse(sx, sy,
                0, x);
            let mut best: i64 = -1;
            if a >= 0 {
                best = moves + 1 + a;
            }
            if b >= 0 && (best < 0
                    || moves + 1 + b
                        < best) {
                best = moves + 1 + b;
            }
            return best;
        }
        if x > y {
            if y == 0 {
                if sx == 0 || x % sx != 0 {
                    return -1;
                }
                let mut q = x / sx;
                let mut k: i64 = 0;
                while q % 2 == 0 {
                    q /= 2;
                    k += 1;
                }
                if q != 1 {
                    return -1;
                }
                return moves + k;
            }
            if x < 2 * y {
                x -= y;
                moves += 1;
                continue;
            }
            let k = star_batch(x, y, sx,
                y == sy);
            if k == 0 {
                return -1;
            }
            x >>= k;
            moves += k;
        } else {
            if x == 0 {
                if sy == 0 || y % sy != 0 {
                    return -1;
                }
                let mut q = y / sy;
                let mut k: i64 = 0;
                while q % 2 == 0 {
                    q /= 2;
                    k += 1;
                }
                if q != 1 {
                    return -1;
                }
                return moves + k;
            }
            if y < 2 * x {
                y -= x;
                moves += 1;
                continue;
            }
            let k = star_batch(y, x, sy,
                x == sx);
            if k == 0 {
                return -1;
            }
            y >>= k;
            moves += k;
        }
    }
}

fn min_moves(sx: i64, sy: i64,
        tx: i64, ty: i64) -> i64 {
    if sx == tx && sy == ty {
        return 0;
    }
    if sx == 0 && sy == 0 {
        return -1;
    }
    star_reverse(sx, sy, tx, ty)
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn draw_coord(state: &mut i64) -> i64 {
    let hi = next_random(state);
    let lo = next_random(state);
    (hi * 32768 + lo) % 1000000000
}

fn main() {
    let mut state: i64 = 3609;
    let mut check: i64 = 0;
    for i in 0..100000 {
        let ans: i64;
        if i % 2 == 0 {
            let sx = next_random(&mut state)
                % 1000;
            let mut sy =
                next_random(&mut state)
                    % 1000;
            if sx == 0 && sy == 0 {
                sy = 1;
            }
            let mut x = sx;
            let mut y = sy;
            let bits1 =
                next_random(&mut state);
            let bits2 =
                next_random(&mut state);
            for j in 0..24 {
                let bit = if j < 15 {
                    (bits1 >> j) % 2
                } else {
                    (bits2 >> (j - 15)) % 2
                };
                let m = x.max(y);
                if bit == 0 {
                    if x + m <= 1000000000 {
                        x += m;
                    }
                } else if y + m
                        <= 1000000000 {
                    y += m;
                }
            }
            ans = min_moves(sx, sy, x, y);
        } else {
            let a = draw_coord(&mut state);
            let b = draw_coord(&mut state);
            let c = draw_coord(&mut state);
            let d = draw_coord(&mut state);
            ans = min_moves(a.min(b),
                c.min(d), a.max(b),
                c.max(d));
        }
        check = (check * 131 + ans + 1)
            % 1000000007;
    }
    println!("100000 cases: checksum {}",
        check);
}
