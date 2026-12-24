// LeetCode #3393 bench -- Rust: the star arm (iterative DP
// over the XOR dimension, one rolling row of 16 counts per
// column) on 24 random 300 x 300 grids from the LCG, values
// and k in 0..16 -- the constraint-size grid, so each case is
// 90000 cells x 16 XOR states. The checksum folds in each
// answer.

fn count_paths_with_xor_value(grid: &[Vec<i64>], k: i64) -> i64 {
    let m = grid.len();
    let n = grid[0].len();
    let mut dp: Vec<Vec<i64>> = (0..n).map(|_| vec![0; 16]).collect();
    for i in 0..m {
        for j in 0..n {
            let mut nxt = vec![0i64; 16];
            for x in 0..16usize {
                let above = if i > 0 { dp[j][x] } else { 0 };
                let left = if j > 0 { dp[j - 1][x] } else { 0 };
                let base = if i == 0 && j == 0 && x == 0 { 1 } else { 0 };
                nxt[x ^ grid[i][j] as usize] = (above + left + base) % 1000000007;
            }
            dp[j] = nxt;
        }
    }
    dp[n - 1][k as usize]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3393;
    let mut check: i64 = 0;
    for _ in 0..24 {
        let k = next_random(&mut seed) % 16;
        let grid: Vec<Vec<i64>> = (0..300)
            .map(|_| (0..300).map(|_| next_random(&mut seed) % 16).collect())
            .collect();
        check = (check * 131 + count_paths_with_xor_value(&grid, k)) % 1000000007;
    }
    println!("24 random cases: checksum {}", check);
}
