// Bench for LeetCode #3704: the star arm on
// 200000 cases generated in the loop. The LCG
// seeded 3704 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536 --
// continues across cases, and each case is n =
// 1000000000000000 - draw, just below the 10^15
// ceiling (draw is at most 32767). Each case
// runs the iterative digit DP over carry by
// alive_a by alive_b, least-significant digit
// first: an alive summand may put 1..9 and stay
// alive or (except at position 0) 0 and
// terminate, a dead summand puts only 0, and
// choosing da forces db through the column sum;
// generation is inside the timed region for
// every implementation. The sink folds each
// answer with fold(check, ans), where
// fold(check, v) = (check * 131 + v) %
// 1000000007 -- ans is below 10^15, so the fold
// is exact in i64 -- and prints "200000 cases:
// checksum N".
//

fn count_no_zero_pairs(n: i64) -> i64 {
    if n < 2 {
        return 0;
    }
    let mut digits: Vec<i64> = Vec::new();
    let mut t = n;
    while t > 0 {
        digits.push(t % 10);
        t /= 10;
    }
    // State index carry * 4 + alive_a * 2
    // + alive_b; both start alive, carry 0.
    let mut dp = [0i64; 8];
    dp[3] = 1;
    for pos in 0..digits.len() {
        let d = digits[pos];
        let mut next = [0i64; 8];
        for carry in 0..2i64 {
            for alive_a in 0..2i64 {
                for alive_b in 0..2i64 {
                    let val = dp[(carry * 4
                        + alive_a * 2 + alive_b)
                        as usize];
                    if val == 0 {
                        continue;
                    }
                    let da_lo = if alive_a == 1
                        && pos == 0 { 1 } else { 0 };
                    let da_hi = if alive_a == 1 {
                        10
                    } else {
                        1
                    };
                    for da in da_lo..da_hi {
                        let next_a = if da > 0 {
                            1
                        } else {
                            0
                        };
                        for carry_out in 0..2i64 {
                            let db = d
                                + 10 * carry_out
                                - carry - da;
                            if db < 0 || db > 9 {
                                continue;
                            }
                            if alive_b == 0
                                && db != 0 {
                                continue;
                            }
                            if alive_b == 1
                                && pos == 0
                                && db == 0 {
                                continue;
                            }
                            let next_b = if db > 0 {
                                1
                            } else {
                                0
                            };
                            next[(carry_out * 4
                                + next_a * 2
                                + next_b)
                                as usize] += val;
                        }
                    }
                }
            }
        }
        dp = next;
    }
    dp[0] + dp[1] + dp[2] + dp[3]
}

fn fold(check: i64, val: i64) -> i64 {
    (check * 131 + val) % 1000000007
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3704;
    let mut check: i64 = 0;
    for _case in 0..200000 {
        let n = 1000000000000000
            - next_random(&mut state);
        check = fold(check,
            count_no_zero_pairs(n));
    }
    println!("200000 cases: checksum {}", check);
}
