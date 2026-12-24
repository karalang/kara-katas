// LeetCode #2387 bench -- Rust: the star arm (binary search the
// value, per-row upper-bound counts) queried 200 times on one
// 499x499 row-sorted grid built from the LCG: each row starts at
// a value under 1000 and steps up by under 2000 per column.

fn count_le(row: &[i64], x: i64) -> i64 {
    let mut lo = 0usize;
    let mut hi = row.len();
    while lo < hi {
        let mid = lo + (hi - lo) / 2;
        if row[mid] <= x {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }
    lo as i64
}

fn matrix_median(grid: &[Vec<i64>]) -> i64 {
    let m = grid.len();
    if m == 0 || grid[0].is_empty() {
        return 0;
    }
    let n = grid[0].len();
    let k = (m * n + 1) / 2;
    let mut lo = grid[0][0];
    let mut hi = grid[0][n - 1];
    for i in 1..m {
        lo = lo.min(grid[i][0]);
        hi = hi.max(grid[i][n - 1]);
    }
    while lo < hi {
        let mid = lo + (hi - lo) / 2;
        let mut count = 0i64;
        for row in grid {
            count += count_le(row, mid);
        }
        if count >= k as i64 {
            hi = mid;
        } else {
            lo = mid + 1;
        }
    }
    lo
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2387;
    let mut grid: Vec<Vec<i64>> = Vec::new();
    for _ in 0..499 {
        let mut row: Vec<i64> = Vec::new();
        let mut value = next_random(&mut seed) % 1000;
        for j in 0..499 {
            if j > 0 {
                value += next_random(&mut seed) % 2000;
            }
            row.push(value);
        }
        grid.push(row);
    }
    let mut check: i64 = 0;
    for _ in 0..200 {
        let got = matrix_median(&grid);
        check = (check * 131 + got) % 1000000007;
    }
    println!("200 queries on a 499x499 grid: checksum {}", check);
}
