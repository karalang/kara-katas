// LeetCode #3530 bench -- Rust: the star
// arm (forward bitmask DP over subsets)
// on 20 cases of n = 20 nodes, scores in
// 1..=100000 and an edge i -> j for i < j
// whenever the LCG draw (seed 3530) is
// 0 mod 16, so about a dozen edges per
// case and tens of thousands of reachable
// order ideals in each 2^20 table.
// Generation is inside the timed region.
// The checksum folds in each case's
// answer.

fn max_profit(
    n: i64,
    edges: &[Vec<i64>],
    score: &[i64],
) -> i64 {
    if n == 0 {
        return 0;
    }
    let mut pre = vec![0i64; n as usize];
    for e in edges {
        pre[e[1] as usize] |= 1 << e[0];
    }
    let size = 1usize << n;
    let mut dp = vec![-1i64; size];
    dp[0] = 0;
    for mask in 0..size {
        let cur = dp[mask];
        if cur < 0 {
            continue;
        }
        let pos = mask.count_ones() as i64 + 1;
        for v in 0..n {
            let bit = 1i64 << v;
            if mask as i64 & bit == 0
                && pre[v as usize] & mask as i64
                    == pre[v as usize]
            {
                let next = mask | bit as usize;
                let cand =
                    cur + score[v as usize] * pos;
                if cand > dp[next] {
                    dp[next] = cand;
                }
            }
        }
    }
    dp[size - 1]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn fold_check(check: i64, got: i64) -> i64 {
    (check * 131 + got % 1000000007) % 1000000007
}

fn main() {
    let n: i64 = 20;
    let mut seed: i64 = 3530;
    let mut check: i64 = 0;
    for _case in 0..20 {
        let mut score: Vec<i64> = Vec::new();
        for _i in 0..n {
            score.push(
                1 + next_random(&mut seed) % 100000,
            );
        }
        let mut edges: Vec<Vec<i64>> = Vec::new();
        for i in 0..n {
            for j in i + 1..n {
                if next_random(&mut seed) % 16 == 0 {
                    edges.push(vec![i, j]);
                }
            }
        }
        check = fold_check(
            check,
            max_profit(n, &edges, &score),
        );
    }
    println!("20 cases: checksum {}", check);
}
