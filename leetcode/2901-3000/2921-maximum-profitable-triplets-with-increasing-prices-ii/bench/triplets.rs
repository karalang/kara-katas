// LeetCode #2921: Maximum Profitable Triplets With Increasing Prices II
// -- the bench's Rust mirror (see triplets.kara).

const TOP: i64 = 5000;

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn raise(tree: &mut [i64], at: i64, value: i64) {
    let mut i = at;
    while (i as usize) < tree.len() {
        tree[i as usize] = tree[i as usize].max(value);
        i += i & -i;
    }
}

fn best_upto(tree: &[i64], at: i64) -> i64 {
    let mut i = at;
    let mut best = 0;
    while i > 0 {
        best = best.max(tree[i as usize]);
        i -= i & -i;
    }
    best
}

fn max_profit(prices: &[i64], profits: &[i64]) -> i64 {
    let n = prices.len();
    let mut left = vec![0i64; n];
    let mut below = vec![0i64; TOP as usize + 1];
    for i in 0..n {
        left[i] = best_upto(&below, prices[i] - 1);
        raise(&mut below, prices[i], profits[i]);
    }
    let mut above = vec![0i64; TOP as usize + 1];
    let mut best = -1;
    for i in (0..n).rev() {
        let right = best_upto(&above, TOP - prices[i]);
        if left[i] > 0 && right > 0 {
            best = best.max(left[i] + profits[i] + right);
        }
        raise(&mut above, TOP + 1 - prices[i], profits[i]);
    }
    best
}

fn main() {
    let (count, rounds, n) = (10, 8i64, 50000);
    let mut seed = 2921i64;
    let mut cases: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..count {
        let prices: Vec<i64> = (0..n).map(|_| 1 + next_random(&mut seed) % 5000).collect();
        let profits: Vec<i64> = (0..n)
            .map(|_| {
                let hi = next_random(&mut seed);
                1 + (hi * 32768 + next_random(&mut seed)) % 1000000
            })
            .collect();
        cases.push((prices, profits));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (prices, profits) in &cases {
            check = (check * 31 + max_profit(prices, profits) + round) % 1000000007;
        }
    }
    println!("{count} cases of {n} items, {rounds} rounds: checksum {check}");
}
