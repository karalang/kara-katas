// LeetCode #3071 -- the bench twin of letter.kara in Rust.

fn minimum_operations_to_write_y(grid: &[Vec<i64>]) -> i64 {
    let n = grid.len();
    let half = n / 2;
    let mut on_y = [0i64; 3];
    let mut off_y = [0i64; 3];
    for i in 0..n {
        for j in 0..n {
            let in_y = if i <= half { j == i || j == n - 1 - i } else { j == half };
            if in_y {
                on_y[grid[i][j] as usize] += 1;
            } else {
                off_y[grid[i][j] as usize] += 1;
            }
        }
    }
    let y_cells = on_y[0] + on_y[1] + on_y[2];
    let rest = (n * n) as i64 - y_cells;
    let mut best = i64::MAX;
    for a in 0..3 {
        for b in 0..3 {
            if a != b {
                best = best.min(y_cells - on_y[a] + rest - off_y[b]);
            }
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size, rounds) = (2000, 49, 10i64);
    let mut seed = 3071;
    let mut grids: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..count {
        grids.push((0..size).map(|_| (0..size).map(|_| next_random(&mut seed) % 3).collect()).collect());
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for grid in grids.iter() {
            check = (check * 31 + minimum_operations_to_write_y(grid) + round) % 1000000007;
        }
    }
    println!("{} grids of {} x {}, {} rounds: checksum {}", count, size, size, rounds, check);
}
