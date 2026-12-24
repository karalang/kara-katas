// LeetCode #3539 bench -- Rust: the star
// arm (iterative DP over index
// positions with used / bits / carry
// state, Pascal binomial coefficients
// and repeated-multiplication powers)
// on 16 cases at the constraint maximum
// m = 30, n = 50, with k in 12..=18
// drawn per case. Each case draws k
// first, then 50 values in 1..=10^8
// from the LCG (seed 3539, two draws
// per value). Generation is inside the
// timed region. The checksum folds in
// every answer as
// check = (check * 131 + x) % 1000000007.

const MOD: i64 = 1000000007;

fn magical_sum(m: i64, k: i64, nums: &[i64]) -> i64 {
    if m < 0 || k < 0 || k > m {
        return 0;
    }
    if m == 0 {
        return 1;
    }
    // Pascal's rule: comb[a * (m + 1) + b]
    // is C(a, b) modulo MOD, a, b <= m.
    let width = (m + 1) as usize;
    let mut comb = vec![0i64; width * width];
    for a in 0..width {
        comb[a * width] = 1;
        comb[a * width + a] = 1;
        for b in 1..a {
            let s = comb[(a - 1) * width + b - 1]
                + comb[(a - 1) * width + b];
            comb[a * width + b] =
                if s >= MOD { s - MOD } else { s };
        }
    }
    // dp[((used * (k + 1)) + bits) * tdim
    // + carry]; carry <= m / 2.
    let tdim = (m / 2 + 1) as usize;
    let size = width * (k + 1) as usize * tdim;
    let mut dp = vec![0i64; size];
    let mut nd = vec![0i64; size];
    dp[0] = 1;
    let mut positions = nums.len() as i64;
    let mut rest = m;
    while rest > 0 {
        positions += 1;
        rest /= 2;
    }
    for pos in 0..positions {
        for x in nd.iter_mut() {
            *x = 0;
        }
        let mut pw = vec![1i64; width];
        if pos < nums.len() as i64 {
            for c in 1..width {
                pw[c] = pw[c - 1]
                    * (nums[pos as usize] % MOD)
                    % MOD;
            }
        }
        let mut wgt = vec![0i64; width * width];
        for used in 0..width {
            for c in 0..(width - used) {
                wgt[used * width + c] =
                    comb[(used + c) * width + c]
                        * pw[c]
                        % MOD;
            }
        }
        for used in 0..width {
            let max_c = if pos < nums.len() as i64 {
                m as usize - used
            } else {
                0
            };
            let bmax = std::cmp::min(k as usize, used);
            for bits in 0..=bmax {
                let tmax = std::cmp::min(
                    (m / 2) as usize,
                    used - bits,
                );
                for carry in 0..=tmax {
                    let v = dp[(used * (k + 1) as usize
                        + bits)
                        * tdim
                        + carry];
                    if v == 0 {
                        continue;
                    }
                    for c in 0..=max_c {
                        let tot = c + carry;
                        let nbits = bits + tot % 2;
                        if nbits > k as usize {
                            continue;
                        }
                        let id = ((used + c)
                            * (k + 1) as usize
                            + nbits)
                            * tdim
                            + tot / 2;
                        let nv = nd[id]
                            + v * wgt[used * width + c]
                                % MOD;
                        nd[id] = if nv >= MOD {
                            nv - MOD
                        } else {
                            nv
                        };
                    }
                }
            }
        }
        std::mem::swap(&mut dp, &mut nd);
    }
    dp[(m as usize * (k + 1) as usize + k as usize)
        * tdim]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3539;
    let mut check: i64 = 0;
    for _case in 0..16 {
        let k = 12 + next_random(&mut seed) % 7;
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..50 {
            let hi = next_random(&mut seed);
            let lo = next_random(&mut seed);
            nums.push(
                1 + (hi * 32768 + lo) % 100000000,
            );
        }
        check = (check * 131 + magical_sum(30, k, &nums))
            % MOD;
    }
    println!("16 cases: checksum {}", check);
}
