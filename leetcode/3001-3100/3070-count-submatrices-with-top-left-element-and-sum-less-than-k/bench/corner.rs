// LeetCode #3070 -- the bench twin of corner.kara in Rust.

fn count_submatrices(grid: &[Vec<i64>], k: i64) -> i64 {
    let rows = grid.len();
    let cols = grid[0].len();
    let mut prefix = vec![vec![0i64; cols + 1]; rows + 1];
    let mut count = 0;
    for i in 0..rows {
        for j in 0..cols {
            prefix[i + 1][j + 1] = prefix[i][j + 1] + prefix[i + 1][j] - prefix[i][j] + grid[i][j];
            if prefix[i + 1][j + 1] <= k {
                count += 1;
            }
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size, rounds) = (3, 1000, 10i64);
    let mut seed = 3070;
    let mut grids: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..count {
        grids.push((0..size).map(|_| (0..size).map(|_| next_random(&mut seed) % 1001).collect()).collect());
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for grid in grids.iter() {
            let found = count_submatrices(grid, 50000000 * (round + 1));
            check = (check * 31 + found) % 1000000007;
        }
    }
    println!("{} grids of {} x {}, {} rounds: checksum {}", count, size, size, rounds, check);
}
