// Bench for LeetCode #3621: the star
// arm on 10000 queries, each with n
// near the 10^15 constraint ceiling
// and k in 1..4, generated in the
// loop from the LCG seeded 3621 --
// state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536 -- continuing across queries.
// Each query draws four times: the
// first three draws combine base
// 32768 into a 45-bit value v = (r1 *
// 32768 + r2) * 32768 + r3, n =
// 500000000000000 + 14 * v (so n lies
// in [5 * 10^14, 9.92 * 10^14],
// always 49 or 50 bits), and k = 1 +
// r4 % 4, covering every attainable
// positive depth. Generation is
// inside the timed region for every
// implementation. The sink folds
// every answer as check = (check *
// 131 + ans) % 1000000007 and prints
// "10000 cases: checksum N".
//

fn star_depth_small(c0: i64) -> i64 {
    let mut c = c0;
    let mut d: i64 = 0;
    while c != 1 {
        c = c.count_ones() as i64;
        d += 1;
    }
    d
}

fn popcount_depth(n: i64, k: i64) -> i64 {
    if n < 1 || k < 0 {
        return 0;
    }
    if k == 0 {
        return 1;
    }
    let mut bits: i64 = 0;
    let mut t = n;
    while t > 0 {
        bits += 1;
        t >>= 1;
    }
    let w = bits + 1;
    let mut comb: Vec<i64> =
        vec![0; (w * w) as usize];
    for i in 0..w {
        comb[(i * w) as usize] = 1;
        comb[(i * w + i) as usize] = 1;
        for j in 1..i {
            comb[(i * w + j) as usize] =
                comb[((i - 1) * w + j - 1)
                    as usize]
                + comb[((i - 1) * w + j)
                    as usize];
        }
    }
    let mut ans: i64 = 0;
    for c in 1..w {
        if star_depth_small(c) != k - 1 {
            continue;
        }
        let mut ones: i64 = 0;
        let mut pos = bits;
        while pos > 0 {
            pos -= 1;
            if (n >> pos) & 1 == 1 {
                let need = c - ones;
                if need >= 0 && need <= pos {
                    ans += comb[(pos * w + need)
                        as usize];
                }
                ones += 1;
                if ones > c {
                    break;
                }
            }
        }
        if ones == c {
            ans += 1;
        }
    }
    if k == 1 {
        ans -= 1;
    }
    ans
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3621;
    let mut check: i64 = 0;
    for _q in 0..10000 {
        let r1 = next_random(&mut state);
        let r2 = next_random(&mut state);
        let r3 = next_random(&mut state);
        let v = (r1 * 32768 + r2) * 32768 + r3;
        let n = 500000000000000 + v * 14;
        let k = 1 + next_random(&mut state) % 4;
        check = (check * 131
            + popcount_depth(n, k))
            % 1000000007;
    }
    println!("10000 cases: checksum {}", check);
}
