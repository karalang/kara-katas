// Mirror of sum.kara (the ★ arm) and its bench.

fn box_area(grid: &[Vec<i64>], top: i64, bottom: i64, left: i64, right: i64) -> i64 {
    let (mut r1, mut r2, mut c1, mut c2) = (bottom + 1, top - 1, right + 1, left - 1);
    for r in top..=bottom {
        for c in left..=right {
            if grid[r as usize][c as usize] == 1 {
                r1 = r1.min(r);
                r2 = r2.max(r);
                c1 = c1.min(c);
                c2 = c2.max(c);
            }
        }
    }
    if r2 < r1 { 0 } else { (r2 - r1 + 1) * (c2 - c1 + 1) }
}

fn minimum_sum(grid: &[Vec<i64>]) -> i64 {
    let rows = grid.len() as i64;
    let cols = grid[0].len() as i64;
    let last_row = rows - 1;
    let last_col = cols - 1;
    let mut best = i64::MAX;
    for i in 0..last_row {
        let top = box_area(grid, 0, i, 0, last_col);
        let bottom = box_area(grid, i + 1, last_row, 0, last_col);
        for j in i + 1..last_row {
            best = best.min(top + box_area(grid, i + 1, j, 0, last_col) + box_area(grid, j + 1, last_row, 0, last_col));
        }
        for j in 0..last_col {
            best = best.min(top + box_area(grid, i + 1, last_row, 0, j) + box_area(grid, i + 1, last_row, j + 1, last_col));
            best = best.min(box_area(grid, 0, i, 0, j) + box_area(grid, 0, i, j + 1, last_col) + bottom);
        }
    }
    for i in 0..last_col {
        let left = box_area(grid, 0, last_row, 0, i);
        let right = box_area(grid, 0, last_row, i + 1, last_col);
        for j in i + 1..last_col {
            best = best.min(left + box_area(grid, 0, last_row, i + 1, j) + box_area(grid, 0, last_row, j + 1, last_col));
        }
        for j in 0..last_row {
            best = best.min(left + box_area(grid, 0, j, i + 1, last_col) + box_area(grid, j + 1, last_row, i + 1, last_col));
            best = best.min(box_area(grid, 0, j, 0, i) + box_area(grid, j + 1, last_row, 0, i) + right);
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3197;
    let mut grids: Vec<Vec<Vec<i64>>> = Vec::new();
    for odds in [2, 5, 20, 100] {
        let mut grid: Vec<Vec<i64>> = (0..30).map(|_| (0..30).map(|_| if next_random(&mut seed) % odds == 0 { 1 } else { 0 }).collect()).collect();
        while grid.iter().map(|row| row.iter().sum::<i64>()).sum::<i64>() < 3 {
            let r = (next_random(&mut seed) % 30) as usize;
            let c = (next_random(&mut seed) % 30) as usize;
            grid[r][c] = 1;
        }
        grids.push(grid);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..10 {
        for grid in grids.iter() {
            let area = minimum_sum(grid);
            total += area;
            check = (check * 31 + area) % 1000000007;
        }
    }
    println!("4 grids of 30 by 30, 10 rounds: area sum {}, checksum {}", total, check);
}
