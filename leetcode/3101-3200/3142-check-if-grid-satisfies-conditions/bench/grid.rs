// LeetCode #3142 -- the ★ arm in Rust: every cell checked against the
// one below it, which must be equal, and the one to its right, which
// must differ.

fn satisfies_conditions(grid: &[Vec<i64>]) -> bool {
    let m = grid.len();
    let n = grid[0].len();
    for i in 0..m {
        for j in 0..n {
            if i + 1 < m && grid[i][j] != grid[i + 1][j] {
                return false;
            }
            if j + 1 < n && grid[i][j] == grid[i][j + 1] {
                return false;
            }
        }
    }
    true
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3142i64;
    let mut grids: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..2000 {
        let mut first: Vec<i64> = Vec::new();
        for j in 0..10 {
            let mut digit = next_random(&mut seed) % 10;
            if j > 0 && digit == first[j - 1] {
                digit = (digit + 1) % 10;
            }
            first.push(digit);
        }
        let mut grid: Vec<Vec<i64>> = (0..10).map(|_| first.clone()).collect();
        if next_random(&mut seed) % 4 == 0 {
            grid[9][9] = (grid[9][9] + 1) % 10;
        }
        grids.push(grid);
    }
    let mut held = 0i64;
    let mut check = 0i64;
    for _ in 0..200 {
        for (case, grid) in grids.iter().enumerate() {
            if satisfies_conditions(grid) {
                held += 1;
                check = (check * 31 + case as i64) % 1000000007;
            }
        }
    }
    println!("2000 grids of 10 by 10, 200 rounds: {held} satisfy, checksum {check}");
}
