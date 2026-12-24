// LeetCode #3429 bench -- Rust: the star arm (DP
// over equidistant pairs, 6 ordered colour-pair
// states) on 50 cost tables from the LCG, each
// n = 10000 houses by 3 colours with costs in
// 0..100000, inside the constraint box
// (n <= 10^5). The checksum folds in each answer.
// Generation is inside the timed region.

fn min_cost(n: usize, cost: &[Vec<i64>]) -> i64 {
    let m = n / 2;
    let left: [usize; 6] = [0, 0, 1, 1, 2, 2];
    let right: [usize; 6] = [1, 2, 0, 2, 0, 1];
    let mut dp: [i64; 6] = [0; 6];
    for s in 0..6 {
        dp[s] = cost[0][left[s]] + cost[n - 1][right[s]];
    }
    for i in 1..m {
        let mut next: [i64; 6] = [0; 6];
        for q in 0..6 {
            let mut best: Option<i64> = None;
            for p in 0..6 {
                if left[p] != left[q] && right[p] != right[q] {
                    best = Some(match best {
                        Some(b) => b.min(dp[p]),
                        None => dp[p],
                    });
                }
            }
            next[q] = best.unwrap() + cost[i][left[q]]
                + cost[n - 1 - i][right[q]];
        }
        dp = next;
    }
    *dp.iter().min().unwrap()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3429;
    let mut check: i64 = 0;
    for _q in 0..50 {
        let mut cost: Vec<Vec<i64>> = Vec::new();
        for _i in 0..10000 {
            let mut row: Vec<i64> = Vec::new();
            for _j in 0..3 {
                row.push(next_random(&mut seed) % 100001);
            }
            cost.push(row);
        }
        let got = min_cost(10000, &cost);
        check = (check * 131 + got) % 1000000007;
    }
    println!("50 queries: checksum {}", check);
}
