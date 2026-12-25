// Bench for LeetCode #3592: the star arm on
// 10000 cases of n = 100 (the constraint
// ceiling), generated in the loop: for case
// c, denomination d is a coin when (d * 37 +
// c * 101) % 11 < 3 (about 27 of the 100
// denominations, a different set per case),
// its ways are computed with the coin-outer
// knapsack, and every tenth case has its
// last entry bumped by one, which either
// forces a coin 100 or makes the case
// impossible, depending on whether 100 was
// already a coin. Generation is inside the
// timed region for every implementation, so
// the generation knapsack and the star arm's
// reconstruction knapsack do comparable work.
// The sink folds every answer list as check =
// (check * 131 + (len + 1)) % 1000000007 and
// then check = (check * 131 + coin) %
// 1000000007 per coin, and prints "10000
// cases: checksum N".

fn find_coins(num_ways: &[i64]) -> Vec<i64> {
    let n = num_ways.len();
    let mut dp = vec![0i64; n + 1];
    dp[0] = 1;
    let mut coins: Vec<i64> = Vec::new();
    for i in 1..=n {
        let gap = num_ways[i - 1] - dp[i];
        if gap == 1 {
            coins.push(i as i64);
            for a in i..=n {
                dp[a] += dp[a - i];
            }
        } else if gap != 0 {
            return Vec::new();
        }
    }
    coins
}

fn main() {
    let mut check: i64 = 0;
    for c in 0..10000i64 {
        let mut dp = vec![0i64; 101];
        dp[0] = 1;
        for d in 1..=100i64 {
            if (d * 37 + c * 101) % 11 < 3 {
                for a in d..=100 {
                    dp[a as usize] +=
                        dp[(a - d) as usize];
                }
            }
        }
        let mut ways: Vec<i64> = dp[1..].to_vec();
        if c % 10 == 9 {
            ways[99] += 1;
        }
        let got = find_coins(&ways);
        check = (check * 131
            + got.len() as i64 + 1)
            % 1000000007;
        for coin in got.iter() {
            check = (check * 131 + *coin)
                % 1000000007;
        }
    }
    println!("10000 cases: checksum {}", check);
}
