// LeetCode #2596: Check Knight Tour Configuration -- the ★ arm in Rust,
// benched: the same check and the same workload as knight.kara.

fn check_valid_grid(grid: &[Vec<i64>]) -> bool {
    if grid[0][0] != 0 {
        return false;
    }
    let n = grid.len();
    let mut places = vec![(0i64, 0i64); n * n];
    for r in 0..n {
        for c in 0..n {
            places[grid[r][c] as usize] = (r as i64, c as i64);
        }
    }
    for step in 1..n * n {
        let (r0, c0) = places[step - 1];
        let (r1, c1) = places[step];
        if (r1 - r0).abs() * (c1 - c0).abs() != 2 {
            return false;
        }
    }
    true
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let cells = [0, 3, 14, 31, 34, 5, 48, 13, 22, 1, 4, 47, 30, 33, 2, 15, 40, 35, 32, 45, 6, 21, 12, 23, 46, 27, 36, 29, 16, 41, 18, 39, 44, 7, 26, 11, 20, 43, 24, 9, 28, 37, 42, 17, 10, 19, 38, 25, 8];
    let mut grid: Vec<Vec<i64>> = (0..7).map(|r| cells[r * 7..r * 7 + 7].to_vec()).collect();
    let mut seed = 2596;
    let mut check: i64 = 0;
    for pass in 0..2000000i64 {
        let a = (next_random(&mut seed) % 49) as usize;
        let b = (next_random(&mut seed) % 49) as usize;
        let held = grid[a / 7][a % 7];
        grid[a / 7][a % 7] = grid[b / 7][b % 7];
        grid[b / 7][b % 7] = held;
        let punched = check_valid_grid(&grid);
        grid[b / 7][b % 7] = grid[a / 7][a % 7];
        grid[a / 7][a % 7] = held;
        let whole = check_valid_grid(&grid);
        check = (check * 7 + if punched { 2 } else { 0 } + if whole { 1 } else { 0 } + pass) % 1000000007;
    }
    println!("2000000 passes over one 7 by 7 tour: checksum {}", check);
}
