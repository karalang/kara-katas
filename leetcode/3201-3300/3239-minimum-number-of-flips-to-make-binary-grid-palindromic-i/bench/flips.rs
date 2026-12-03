// LeetCode #3239 -- rows and columns are made palindromic apart: each
// pair of cells mirrored in a row costs one flip when they differ, and
// likewise down a column. Two pointers walk in from both ends of every
// row and every column, and the cheaper total is the answer. O(m n)

fn min_flips(grid: &[Vec<i64>]) -> i64 {
    let (m, n) = (grid.len(), grid[0].len());
    let mut rows = 0i64;
    for r in 0..m {
        let (mut i, mut j) = (0usize, n - 1);
        while i < j {
            if grid[r][i] != grid[r][j] {
                rows += 1;
            }
            i += 1;
            j -= 1;
        }
    }
    let mut columns = 0i64;
    for c in 0..n {
        let (mut i, mut j) = (0usize, m - 1);
        while i < j {
            if grid[i][c] != grid[j][c] {
                columns += 1;
            }
            i += 1;
            j -= 1;
        }
    }
    rows.min(columns)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_grid(m: i64, n: i64, one_in: i64, seed: &mut i64) -> Vec<Vec<i64>> {
    // an m by n grid, each cell a 1 one time in one_in
    (0..m).map(|_| (0..n).map(|_| if next_random(seed) % one_in == 0 { 1 } else { 0 }).collect()).collect()
}

fn main() {
    // 30 grids of up to 200000 cells, the constraints' most, 100 to 999
    // rows, a 1 one time in 2 to 5; all drawn before any is answered,
    // each answered 4 rounds over
    let mut seed = 3239i64;
    let mut grids: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..30 {
        let m = 100 + next_random(&mut seed) % 900;
        let one_in = 2 + next_random(&mut seed) % 4;
        grids.push(random_grid(m, 200000 / m, one_in, &mut seed));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for _ in 0..4 {
        for grid in &grids {
            let flips = min_flips(grid);
            total += flips;
            check = (check * 31 + flips) % 1000000007;
        }
    }
    println!("30 grids of up to 200000 cells, 4 rounds: flip sum {}, checksum {}", total, check);
}
