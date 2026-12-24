// LeetCode #3446 bench -- Rust: the star arm
// (group cells by diagonal d = i - j, sort each
// diagonal -- non-increasing for d >= 0,
// non-decreasing for d < 0 -- write it back) on
// 25 random 160x160 matrices from the LCG,
// values -10000..10000. The checksum folds in
// every output cell + 100000, row-major.
// Generation is inside the timed region.

fn sort_matrix(grid: &[Vec<i64>]) -> Vec<Vec<i64>> {
    let n = grid.len() as i64;
    let mut out = grid.to_vec();
    for d in 1 - n..n {
        let i0 = if d > 0 { d } else { 0 };
        let j0 = i0 - d;
        let len = n - i0.max(j0);
        let mut diag: Vec<i64> = (0..len)
            .map(|k| out[(i0 + k) as usize][(j0 + k) as usize])
            .collect();
        if d >= 0 {
            diag.sort_by(|a, b| b.cmp(a));
        } else {
            diag.sort();
        }
        for k in 0..len {
            out[(i0 + k) as usize][(j0 + k) as usize] = diag[k as usize];
        }
    }
    out
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3446;
    let mut check: i64 = 0;
    for _case in 0..25 {
        let mut grid: Vec<Vec<i64>> = Vec::new();
        for _i in 0..160 {
            let mut row: Vec<i64> = Vec::new();
            for _j in 0..160 {
                row.push(next_random(&mut seed) % 20001 - 10000);
            }
            grid.push(row);
        }
        let out = sort_matrix(&grid);
        for row in &out {
            for cell in row {
                check = (check * 131 + cell + 100000) % 1000000007;
            }
        }
    }
    println!("25 queries: checksum {}", check);
}
