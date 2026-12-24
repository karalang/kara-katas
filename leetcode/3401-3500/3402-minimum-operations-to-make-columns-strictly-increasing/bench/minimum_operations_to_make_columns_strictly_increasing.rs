// LeetCode #3402 bench -- Rust: the star arm (scan each
// column carrying the previous fixed value) on 4000
// random 50 x 50 grids from the LCG, values in 0..2500.
// The checksum folds in each answer. Generation is inside
// the timed region for every implementation.

fn minimum_operations(grid: &[Vec<i64>]) -> i64 {
    if grid.is_empty() {
        return 0;
    }
    let n = grid[0].len();
    (0..n)
        .map(|j| {
            grid.iter()
                .map(|row| row[j])
                .scan(-1i64, |prev, v| {
                    let cur = if v > *prev { v } else { *prev + 1 };
                    *prev = cur;
                    Some(cur - v)
                })
                .sum::<i64>()
        })
        .sum()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3402;
    let mut check: i64 = 0;
    for _ in 0..4000 {
        let grid: Vec<Vec<i64>> = (0..50)
            .map(|_| (0..50).map(|_| next_random(&mut seed) % 2500).collect())
            .collect();
        check = (check * 131 + minimum_operations(&grid)) % 1000000007;
    }
    println!("4000 random cases: checksum {}", check);
}
