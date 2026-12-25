// LeetCode #3573 bench -- Rust: the star
// arm (rolling dynamic programming over
// neutral/long/short rows indexed by
// completed transactions, each day's rows
// computed from the previous day's only)
// on 40 cases of n = 1000 prices with k =
// 250, generated in the loop from the LCG
// (seed 3573, continuing across cases):
// each price combines two draws as (hi *
// 32768 + lo) % 1000000000 + 1.
// Generation is inside the timed region
// for every implementation. The sink
// folds every answer as check = (check *
// 131 + got % 1000000007) % 1000000007,
// reducing got first because a profit can
// exceed the modulus.

const NEG: i64 = -1000000000000000000;

fn maximum_profit(prices: &[i64], k: i64)
        -> i64 {
    let kk = k as usize;
    let mut neutral = vec![NEG; kk + 1];
    neutral[0] = 0;
    let mut long_pos = vec![NEG; kk + 1];
    let mut short_pos = vec![NEG; kk + 1];
    let mut next_neutral = vec![NEG; kk + 1];
    let mut next_long = vec![NEG; kk + 1];
    let mut next_short = vec![NEG; kk + 1];
    for &p in prices {
        for t in 0..=kk {
            let mut best = neutral[t];
            if t > 0 {
                best = best.max(long_pos[t - 1] + p);
                best = best.max(short_pos[t - 1] - p);
            }
            next_neutral[t] = best;
            if t < kk {
                next_long[t] =
                    long_pos[t].max(neutral[t] - p);
                next_short[t] =
                    short_pos[t].max(neutral[t] + p);
            } else {
                next_long[t] = NEG;
                next_short[t] = NEG;
            }
        }
        std::mem::swap(&mut neutral,
            &mut next_neutral);
        std::mem::swap(&mut long_pos,
            &mut next_long);
        std::mem::swap(&mut short_pos,
            &mut next_short);
    }
    let mut ans = 0i64;
    for t in 0..=kk {
        ans = ans.max(neutral[t]);
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3573i64;
    let mut check = 0i64;
    for _case in 0..40 {
        let mut prices = Vec::new();
        for _i in 0..1000 {
            let hi = next_random(&mut seed);
            let lo = next_random(&mut seed);
            prices.push((hi * 32768 + lo)
                % 1000000000 + 1);
        }
        let got = maximum_profit(&prices, 250);
        check = (check * 131
            + got % 1000000007) % 1000000007;
    }
    println!("40 cases: checksum {}", check);
}
