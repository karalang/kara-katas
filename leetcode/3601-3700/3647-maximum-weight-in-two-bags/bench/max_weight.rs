// Bench for LeetCode #3647: the star arm
// (reachable load-pair grid, both loads
// scanned downward per item) on 24 cases
// generated in the loop. Each case has 10
// items with weights 70 + draw % 31 and
// capacities w1 = w2 = 300, the capacity
// ceiling, drawn from the LCG seeded 3647
// (state = (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536),
// continuing across cases. Ten heavy items
// rather than 100 light ones: at 100 items
// the subset sums are so dense that every
// answer saturates at 600 and the sink
// stops discriminating, while 10 items of
// weight 70..100 keep the grid at the full
// 301 x 301 ceiling and the answers spread
// over 520..593, none of them full.
// Generation is inside the timed region for
// every implementation. The sink folds every
// answer as check = (check * 131 + ans) %
// 1000000007 and prints "24 cases: checksum
// N".
//

fn max_weight(weights: &[i64], w1: i64,
    w2: i64) -> i64
{
    let stride = (w2 + 1) as usize;
    let mut dp = vec![false;
        (w1 + 1) as usize * stride];
    dp[0] = true;
    for &x in weights {
        for a in (0..=w1).rev() {
            for b in (0..=w2).rev() {
                if dp[a as usize * stride
                    + b as usize]
                {
                    if a + x <= w1 {
                        dp[(a + x) as usize
                            * stride
                            + b as usize] = true;
                    }
                    if b + x <= w2 {
                        dp[a as usize * stride
                            + (b + x) as usize]
                            = true;
                    }
                }
            }
        }
    }
    let mut best: i64 = 0;
    for a in 0..=w1 {
        for b in 0..=w2 {
            if dp[a as usize * stride
                + b as usize]
                && a + b > best
            {
                best = a + b;
            }
        }
    }
    best
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3647;
    let mut check: i64 = 0;
    for _case in 0..24 {
        let mut weights: Vec<i64> = Vec::new();
        for _i in 0..10 {
            weights.push(
                70 + next_random(&mut state) % 31);
        }
        let ans = max_weight(&weights, 300, 300);
        check = (check * 131 + ans) % 1000000007;
    }
    println!("24 cases: checksum {}", check);
}
