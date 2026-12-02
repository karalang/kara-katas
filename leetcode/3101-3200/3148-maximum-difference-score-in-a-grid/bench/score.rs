// LeetCode #3148 -- the ★ arm in Rust: a path's score is its last cell
// less its first, so each cell's best is itself less the least cell of
// the rectangle up and to its left, not counting itself.

fn max_score(grid: &[Vec<i64>]) -> i64 {
    let m = grid.len();
    let n = grid[0].len();
    let none = i64::MAX;
    let mut least = vec![vec![none; n]; m];
    let mut best = i64::MIN;
    for i in 0..m {
        for j in 0..n {
            let above = if i > 0 { least[i - 1][j] } else { none };
            let beside = if j > 0 { least[i][j - 1] } else { none };
            let before = above.min(beside);
            if before != none {
                best = best.max(grid[i][j] - before);
            }
            least[i][j] = before.min(grid[i][j]);
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let shapes = [(316, 316), (2, 50000), (50000, 2), (100, 1000), (1000, 100), (250, 400)];
    let mut seed = 3148i64;
    let mut grids: Vec<Vec<Vec<i64>>> = Vec::new();
    for &(m, n) in shapes.iter() {
        let grid: Vec<Vec<i64>> = (0..m)
            .map(|_| {
                (0..n)
                    .map(|_| {
                        let a = next_random(&mut seed);
                        let b = next_random(&mut seed);
                        1 + (a * 32768 + b) % 100000
                    })
                    .collect()
            })
            .collect();
        grids.push(grid);
    }
    let mut check = 0i64;
    for _ in 0..20 {
        for grid in grids.iter() {
            check = (check * 31 + max_score(grid) + 100000) % 1000000007;
        }
    }
    println!("6 grids of 10^5 cells, 20 rounds: checksum {check}");
}
