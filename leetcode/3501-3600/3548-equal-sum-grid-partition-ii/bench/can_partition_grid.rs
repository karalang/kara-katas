// LeetCode #3548 bench -- Rust: the
// star arm (prefix sums swept in both
// cut directions, a value-frequency
// HashMap for each side of the cut,
// and the rectangle characterization
// of removable cells) on 200 grids of
// 60x60 cells, values 1..100000 drawn
// row by row from the LCG (seed 3548).
// Generation is inside the timed
// region. The checksum folds in every
// answer bit (1 for true, 0 for
// false) as check = (check * 131 +
// bit + 1) % 1000000007.

use std::collections::HashMap;

fn bump_freq(freq: &mut HashMap<i64, i64>,
             value: i64, delta: i64) {
    *freq.entry(value).or_insert(0) += delta;
}

// Can a cell of value `diff` be removed
// from the rectangle rows r0..r1,
// columns c0..c1 (whose cell values are
// counted in `freq`) leaving a non-empty
// connected remainder?
fn removable(grid: &Vec<Vec<i64>>,
             r0: i64, r1: i64,
             c0: i64, c1: i64,
             freq: &HashMap<i64, i64>,
             diff: i64) -> bool {
    let rows = r1 - r0;
    let cols = c1 - c0;
    if rows >= 2 && cols >= 2 {
        return freq.get(&diff)
            .copied().unwrap_or(0) > 0;
    }
    if rows == 1 && cols >= 2 {
        return grid[r0 as usize]
                   [c0 as usize] == diff
            || grid[r0 as usize]
                   [(c1 - 1) as usize] == diff;
    }
    if cols == 1 && rows >= 2 {
        return grid[r0 as usize]
                   [c0 as usize] == diff
            || grid[(r1 - 1) as usize]
                   [c0 as usize] == diff;
    }
    false
}

fn can_partition_grid(
        grid: &Vec<Vec<i64>>) -> bool {
    let m = grid.len() as i64;
    if m == 0 {
        return false;
    }
    let n = grid[0].len() as i64;
    let mut total: i64 = 0;
    for row in grid.iter() {
        for x in row.iter() {
            total += *x;
        }
    }
    // Horizontal cuts: the top section
    // grows one row at a time.
    let mut top_freq: HashMap<i64, i64> =
        HashMap::new();
    let mut bottom_freq: HashMap<i64, i64> =
        HashMap::new();
    for row in grid.iter() {
        for x in row.iter() {
            bump_freq(&mut bottom_freq, *x, 1);
        }
    }
    let mut top_sum: i64 = 0;
    for k in 1..m {
        for j in 0..n {
            let v = grid[(k - 1) as usize]
                        [j as usize];
            bump_freq(&mut top_freq, v, 1);
            bump_freq(&mut bottom_freq, v, -1);
            top_sum += v;
        }
        let bottom_sum = total - top_sum;
        if top_sum == bottom_sum {
            return true;
        }
        if top_sum > bottom_sum
                && removable(grid, 0, k, 0, n,
                    &top_freq,
                    top_sum - bottom_sum) {
            return true;
        }
        if bottom_sum > top_sum
                && removable(grid, k, m, 0, n,
                    &bottom_freq,
                    bottom_sum - top_sum) {
            return true;
        }
    }
    // Vertical cuts: the left section
    // grows one column at a time.
    let mut left_freq: HashMap<i64, i64> =
        HashMap::new();
    let mut right_freq: HashMap<i64, i64> =
        HashMap::new();
    for row in grid.iter() {
        for x in row.iter() {
            bump_freq(&mut right_freq, *x, 1);
        }
    }
    let mut left_sum: i64 = 0;
    for k in 1..n {
        for i in 0..m {
            let v = grid[i as usize]
                        [(k - 1) as usize];
            bump_freq(&mut left_freq, v, 1);
            bump_freq(&mut right_freq, v, -1);
            left_sum += v;
        }
        let right_sum = total - left_sum;
        if left_sum == right_sum {
            return true;
        }
        if left_sum > right_sum
                && removable(grid, 0, m, 0, k,
                    &left_freq,
                    left_sum - right_sum) {
            return true;
        }
        if right_sum > left_sum
                && removable(grid, 0, m, k, n,
                    &right_freq,
                    right_sum - left_sum) {
            return true;
        }
    }
    false
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3548;
    let mut check: i64 = 0;
    for _case in 0..200 {
        let mut grid: Vec<Vec<i64>> =
            Vec::new();
        for _i in 0..60 {
            let mut row: Vec<i64> = Vec::new();
            for _j in 0..60 {
                row.push(1
                    + next_random(&mut seed)
                        % 100000);
            }
            grid.push(row);
        }
        let mut bit: i64 = 0;
        if can_partition_grid(&grid) {
            bit = 1;
        }
        check = (check * 131 + bit + 1)
            % 1000000007;
    }
    println!("200 cases: checksum {}", check);
}
