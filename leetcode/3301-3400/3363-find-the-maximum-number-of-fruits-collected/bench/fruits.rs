// LeetCode #3363 -- the bench in Rust, the ★ arm: the diagonal for the
// child from the top left, a walk down the rows keeping the best for each
// column for the child from the top right, and the same walk over the
// grid transposed for the child from the bottom left.

fn max_collected_fruits(fruits: &Vec<Vec<i64>>) -> i64 {
    let n = fruits.len();
    let diagonal: i64 = (0..n).map(|i| fruits[i][i]).sum();
    let transposed: Vec<Vec<i64>> = (0..n).map(|j| (0..n).map(|i| fruits[i][j]).collect()).collect();
    diagonal + from_top_right(fruits) + from_top_right(&transposed)
}

fn from_top_right(fruits: &Vec<Vec<i64>>) -> i64 {
    let n = fruits.len();
    let mut best: Vec<i64> = vec![-1; n];
    best[n - 1] = fruits[0][n - 1];
    for i in 1..n {
        let mut next: Vec<i64> = vec![-1; n];
        for j in i.max(n - 1 - i)..n {
            let mut came = -1;
            for k in j.saturating_sub(1)..(j + 2).min(n) {
                came = came.max(best[k]);
            }
            if came >= 0 {
                next[j] = came + if j == i { 0 } else { fruits[i][j] };
            }
        }
        best = next;
    }
    best[n - 1]
}

// ---- the bench ---------------------------------------------------------

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // a 1000 by 1000 grid, the constraints' most, values up to 1000 drawn
    // once; then 12 rounds, the r-th setting one room to (37 r) % 1001
    // and answering again
    let mut seed: i64 = 3363;
    let n: usize = 1000;
    let mut grid: Vec<Vec<i64>> = (0..n).map(|_| (0..n).map(|_| next_random(&mut seed) % 1001).collect()).collect();
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..12usize {
        grid[r * 7919 % n][r * 104729 % n] = (r * 37 % 1001) as i64;
        let got = max_collected_fruits(&grid);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    println!("12 rounds over 1000 by 1000 rooms: sum {}, checksum {}", total, check);
}
