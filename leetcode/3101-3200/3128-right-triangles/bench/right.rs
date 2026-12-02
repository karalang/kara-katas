// LeetCode #3128 bench -- the ★ arm: every 1 is the right-angle corner of
// (ones in its row less itself) x (ones in its column less itself)
// triangles.

fn number_of_right_triangles(grid: &[Vec<i64>]) -> i64 {
    let rows = grid.len();
    let cols = grid[0].len();
    let mut in_row = vec![0i64; rows];
    let mut in_col = vec![0i64; cols];
    for i in 0..rows {
        for j in 0..cols {
            in_row[i] += grid[i][j];
            in_col[j] += grid[i][j];
        }
    }
    let mut total = 0i64;
    for i in 0..rows {
        for j in 0..cols {
            if grid[i][j] == 1 {
                total += (in_row[i] - 1) * (in_col[j] - 1);
            }
        }
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rows, cols) = (8i64, 1000, 1000);
    let mut seed = 3128i64;
    let grids: Vec<Vec<Vec<i64>>> = (0..count)
        .map(|g| {
            let ones = 1 + g;
            (0..rows).map(|_| (0..cols).map(|_| if next_random(&mut seed) % 10 < ones { 1 } else { 0 }).collect()).collect()
        })
        .collect();
    let mut check = 0i64;
    for _ in 0..3 {
        for grid in &grids {
            check = (check * 31 + number_of_right_triangles(grid) % 1000000007) % 1000000007;
        }
    }
    println!("{count} grids of {rows} x {cols}, 3 rounds: checksum {check}");
}
