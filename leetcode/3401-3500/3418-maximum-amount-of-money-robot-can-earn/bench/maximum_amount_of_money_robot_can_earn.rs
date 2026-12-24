// LeetCode #3418 bench -- Rust: the star arm
// (rolling-row DP with three neutralization layers)
// on 5 grids from the LCG, each 500x500 (the
// constraint maximum) with values in -1000..1000.
// The checksum folds in each answer. Generation is
// inside the timed region.

fn maximum_amount(coins: &[Vec<i64>]) -> i64 {
    if coins.is_empty() || coins[0].is_empty() {
        return 0;
    }
    let m = coins.len();
    let n = coins[0].len();
    let neg = -1000000000i64;
    let mut prev: Vec<[i64; 3]> = vec![[neg, neg, neg]; n];
    for i in 0..m {
        let mut cur: Vec<[i64; 3]> = vec![[neg, neg, neg]; n];
        for j in 0..n {
            let v = coins[i][j];
            for k in 0..3 {
                let (mut best, mut best_prev_layer) = if i == 0 && j == 0 {
                    (0, 0)
                } else {
                    (neg, neg)
                };
                if i > 0 {
                    best = best.max(prev[j][k]);
                    if k > 0 {
                        best_prev_layer = best_prev_layer.max(prev[j][k - 1]);
                    }
                }
                if j > 0 {
                    best = best.max(cur[j - 1][k]);
                    if k > 0 {
                        best_prev_layer = best_prev_layer.max(cur[j - 1][k - 1]);
                    }
                }
                let mut cand = best + v;
                if v < 0 && k > 0 {
                    cand = cand.max(best_prev_layer);
                }
                cur[j][k] = cand;
            }
        }
        prev = cur;
    }
    prev[n - 1][2]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3418;
    let mut check: i64 = 0;
    for _q in 0..5 {
        let mut grid: Vec<Vec<i64>> = Vec::new();
        for _i in 0..500 {
            let mut row: Vec<i64> = Vec::new();
            for _j in 0..500 {
                row.push(next_random(&mut seed) % 2001 - 1000);
            }
            grid.push(row);
        }
        let got = maximum_amount(&grid);
        check = ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007;
    }
    println!("5 queries: checksum {}", check);
}
