// LeetCode #2639: Find the Width of Columns of a Grid -- the ★ arm in
// Rust, benched: each number's digits counted by dividing by 10, one more
// for a minus sign, the longest in each column, and the same workload as
// width.kara.

fn length(x: i64) -> i64 {
    let mut digits = 1;
    let mut rest = x.abs() / 10;
    while rest > 0 {
        digits += 1;
        rest /= 10;
    }
    if x < 0 { digits + 1 } else { digits }
}

fn find_column_width(grid: &[Vec<i64>]) -> Vec<i64> {
    let mut widths = vec![0i64; grid[0].len()];
    for row in grid {
        for j in 0..row.len() {
            widths[j] = widths[j].max(length(row[j]));
        }
    }
    widths
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn number(seed: &mut i64) -> i64 {
    let digits = next_random(seed) % 9 + 1;
    let mut bound = 1i64;
    for _ in 0..digits {
        bound *= 10;
    }
    let hi = next_random(seed);
    let x = (hi * 32768 + next_random(seed)) % bound;
    if next_random(seed) % 2 == 0 { x } else { -x }
}

fn main() {
    let n = 200i64;
    let mut seed = 2639i64;
    let mut grid: Vec<Vec<i64>> = Vec::new();
    for _ in 0..n {
        let mut row = Vec::new();
        for _ in 0..n {
            row.push(number(&mut seed));
        }
        grid.push(row);
    }
    let mut check = 0i64;
    for pass in 0..1000i64 {
        for _ in 0..50 {
            let i = next_random(&mut seed) % n;
            let j = next_random(&mut seed) % n;
            grid[i as usize][j as usize] = number(&mut seed);
        }
        let total: i64 = find_column_width(&grid).iter().sum();
        check = (check * 31 + total + pass) % 1000000007;
    }
    println!("1000 passes over a 200 by 200 grid: checksum {}", check);
}
