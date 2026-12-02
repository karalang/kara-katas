// LeetCode #2907: Maximum Profitable Triplets With Increasing Prices I --
// the bench's Rust mirror (see triplets.kara).

fn max_profit(prices: &[i64], profits: &[i64]) -> i64 {
    let n = prices.len();
    let mut best = -1;
    for j in 1..n - 1 {
        let mut left = 0;
        for i in 0..j {
            if prices[i] < prices[j] {
                left = left.max(profits[i]);
            }
        }
        let mut right = 0;
        for k in j + 1..n {
            if prices[k] > prices[j] {
                right = right.max(profits[k]);
            }
        }
        if left > 0 && right > 0 {
            best = best.max(left + profits[j] + right);
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds, n) = (16, 2i64, 2000);
    let mut seed = 2907i64;
    let mut cases: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..count {
        let top = 1 + next_random(&mut seed) % 1000000;
        let prices: Vec<i64> = (0..n)
            .map(|_| {
                let a = next_random(&mut seed);
                1 + (a * 32768 + next_random(&mut seed)) % top
            })
            .collect();
        let profits: Vec<i64> = (0..n)
            .map(|_| {
                let a = next_random(&mut seed);
                1 + (a * 32768 + next_random(&mut seed)) % 1000000
            })
            .collect();
        cases.push((prices, profits));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for round in 0..rounds {
        for (prices, profits) in cases.iter() {
            let best = max_profit(prices, profits);
            total += best;
            check = (check * 31 + best + 1 + round) % 1000000007;
        }
    }
    println!("{count} cases of {n}, {rounds} rounds: profits total {total}, checksum {check}");
}
