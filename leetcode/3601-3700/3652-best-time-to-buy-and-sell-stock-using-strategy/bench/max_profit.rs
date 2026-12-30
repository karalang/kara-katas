// Bench for LeetCode #3652: the star
// arm on 200 cases generated in the
// loop. Each case has n = 20000 days
// drawn from the LCG seeded 3652 --
// state = (state * 1103515245 +
// 12345) % 2147483648, draw = state
// / 65536 -- continuing across cases.
// Per case, in order: k = 2 * (1 +
// draw % 5000), an even window of
// 2..10000 days; then prices uniform
// in 1..100000; then strategy
// uniform in -1..1. The star arm
// sums the base profit, builds the
// first window's gain, and slides it
// across the array with three O(1)
// updates per step, so every case is
// a full generation pass plus a full
// scan and no case can finish early.
// Generation is inside the timed
// region for every implementation.
// The sink folds every answer as
// check = (check * 131 + ans +
// 2000000001) % 1000000007, the
// offset keeping the fold positive
// since |ans| <= 20000 * 100000 =
// 2000000000, and prints "200 cases:
// checksum N".

fn max_profit(prices: &[i64],
        strategy: &[i64], k: i64) -> i64 {
    let base: i64 = prices.iter()
        .zip(strategy.iter())
        .map(|(p, s)| p * s).sum();
    if k < 2 || k > prices.len() as i64
            || k % 2 != 0
            || strategy.len() != prices.len() {
        return base;
    }
    let k = k as usize;
    let half = k / 2;
    let mut gain: i64 = 0;
    for i in 0..k {
        gain -= strategy[i] * prices[i];
        if i >= half {
            gain += prices[i];
        }
    }
    let mut best_gain = 0.max(gain);
    for start in 1..prices.len() - k + 1 {
        gain += strategy[start - 1]
            * prices[start - 1];
        gain -= prices[start + half - 1];
        gain += prices[start + k - 1]
            - strategy[start + k - 1]
                * prices[start + k - 1];
        best_gain = best_gain.max(gain);
    }
    base + best_gain
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let n: usize = 20000;
    let mut state: i64 = 3652;
    let mut check: i64 = 0;
    for _case in 0..200 {
        let k = 2 * (1
            + next_random(&mut state) % 5000);
        let mut prices: Vec<i64> =
            Vec::with_capacity(n);
        for _i in 0..n {
            prices.push(1
                + next_random(&mut state)
                    % 100000);
        }
        let mut strategy: Vec<i64> =
            Vec::with_capacity(n);
        for _i in 0..n {
            strategy.push(
                next_random(&mut state) % 3
                    - 1);
        }
        let ans = max_profit(&prices,
            &strategy, k);
        check = (check * 131 + ans
            + 2000000001) % 1000000007;
    }
    println!("200 cases: checksum {}", check);
}
