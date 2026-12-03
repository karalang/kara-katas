// Mirror of area.kara (the ★ arm) and its bench.

fn minimum_area(grid: &[Vec<i64>]) -> i64 {
    let (mut top, mut bottom) = (grid.len() as i64, -1i64);
    let (mut left, mut right) = (grid[0].len() as i64, -1i64);
    for (r, row) in grid.iter().enumerate() {
        for (c, &cell) in row.iter().enumerate() {
            if cell == 1 {
                top = top.min(r as i64);
                bottom = bottom.max(r as i64);
                left = left.min(c as i64);
                right = right.max(c as i64);
            }
        }
    }
    (bottom - top + 1) * (right - left + 1)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3195;
    let mut grids: Vec<Vec<Vec<i64>>> = Vec::new();
    for t in 0..4 {
        let mut grid = vec![vec![0i64; 1000]; 1000];
        for _ in 0..50 * (t + 1) {
            let r = (next_random(&mut seed) % 1000) as usize;
            let c = (next_random(&mut seed) % 1000) as usize;
            grid[r][c] = 1;
        }
        grids.push(grid);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..50 {
        for grid in grids.iter() {
            let area = minimum_area(grid);
            total += area;
            check = (check * 31 + area) % 1000000007;
        }
    }
    println!("4 grids of 1000 by 1000, 50 rounds: area sum {}, checksum {}", total, check);
}
