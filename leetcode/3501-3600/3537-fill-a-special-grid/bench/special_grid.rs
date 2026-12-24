// LeetCode #3537 bench -- Rust: the star
// arm (recursive quadrant fill with a
// running value) on 8 grids of order
// n = 10, each 1024 by 1024. Every grid
// is built fresh inside the timed
// region -- there is no other input to
// generate, the order is the whole
// input -- and the checksum folds in
// every cell in row-major order, then
// the side length, per grid.

fn fill_quadrant(
    grid: &mut Vec<Vec<i64>>,
    row: usize,
    col: usize,
    size: usize,
    value: &mut i64,
) {
    if size == 1 {
        grid[row][col] = *value;
        *value += 1;
    } else {
        let half = size / 2;
        // Top-right, bottom-right,
        // bottom-left, top-left.
        fill_quadrant(grid, row, col + half,
                      half, value);
        fill_quadrant(grid, row + half,
                      col + half, half, value);
        fill_quadrant(grid, row + half, col,
                      half, value);
        fill_quadrant(grid, row, col, half,
                      value);
    }
}

fn special_grid(n: i64) -> Vec<Vec<i64>> {
    let size = 1usize << n;
    let mut grid: Vec<Vec<i64>> =
        vec![vec![0; size]; size];
    let mut value: i64 = 0;
    fill_quadrant(&mut grid, 0, 0, size,
                  &mut value);
    grid
}

fn fold_grid(check: i64,
             grid: Vec<Vec<i64>>) -> i64 {
    let mut folded = check;
    for row in &grid {
        for value in row {
            folded = (folded * 131 + value)
                % 1000000007;
        }
    }
    (folded * 131 + grid.len() as i64)
        % 1000000007
}

fn main() {
    let mut check: i64 = 0;
    for _grid in 0..8 {
        check = fold_grid(check,
                          special_grid(10));
    }
    println!("8 grids: checksum {}", check);
}
