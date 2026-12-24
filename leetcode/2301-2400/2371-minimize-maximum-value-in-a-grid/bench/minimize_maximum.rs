// LeetCode #2371 bench -- Rust: the star arm (sort cells by value,
// rank = max(row_max, col_max) + 1) on 20000 random cases from the
// LCG: grids 1..12 by 1..12 holding a shuffled 1..m*n.

fn minimize_maximum(grid: &[Vec<i64>]) -> Vec<Vec<i64>> {
    let m = grid.len();
    if m == 0 {
        return Vec::new();
    }
    let n = grid[0].len();
    let mut cells: Vec<(i64, usize, usize)> = Vec::new();
    for r in 0..m {
        for c in 0..n {
            cells.push((grid[r][c], r, c));
        }
    }
    cells.sort();
    let mut row_max = vec![0i64; m];
    let mut col_max = vec![0i64; n];
    let mut ans = vec![vec![0i64; n]; m];
    for &(_, r, c) in &cells {
        let rank = row_max[r].max(col_max[c]) + 1;
        ans[r][c] = rank;
        row_max[r] = rank;
        col_max[c] = rank;
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2371;
    let mut check: i64 = 0;
    for _ in 0..20000 {
        let m = (1 + next_random(&mut seed) % 12) as usize;
        let n = (1 + next_random(&mut seed) % 12) as usize;
        let k = m * n;
        let mut vals: Vec<i64> = (1..=k as i64).collect();
        let mut i = k - 1;
        while i > 0 {
            let j = (next_random(&mut seed) % (i as i64 + 1)) as usize;
            vals.swap(i, j);
            i -= 1;
        }
        let mut grid = vec![vec![0i64; n]; m];
        for r in 0..m {
            for c in 0..n {
                grid[r][c] = vals[r * n + c];
            }
        }
        for row in minimize_maximum(&grid) {
            for got in row {
                check = (check * 131 + got) % 1000000007;
            }
        }
    }
    println!("20000 random cases: checksum {}", check);
}
