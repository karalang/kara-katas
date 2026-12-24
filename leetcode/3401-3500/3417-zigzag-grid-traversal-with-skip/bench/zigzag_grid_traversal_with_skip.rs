// LeetCode #3417 bench -- Rust: the star arm (index
// arithmetic over the even zigzag positions) on 60
// grids from the LCG, each 300x300 with values
// 1..2500. That is far beyond the constraint maximum
// of 50x50 -- bench only, so the traversal itself is
// measurable. The checksum folds in each answer's
// length, then each kept value. Generation is inside
// the timed region.

fn zigzag_traversal(grid: &[Vec<i64>]) -> Vec<i64> {
    if grid.is_empty() || grid[0].is_empty() {
        return Vec::new();
    }
    let n = grid[0].len() as i64;
    let total = grid.len() as i64 * n;
    (0..total)
        .step_by(2)
        .map(|p| {
            let r = (p / n) as usize;
            let off = p % n;
            if r % 2 == 0 {
                grid[r][off as usize]
            } else {
                grid[r][(n - 1 - off) as usize]
            }
        })
        .collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3417;
    let mut check: i64 = 0;
    for _ in 0..60 {
        let mut grid: Vec<Vec<i64>> = Vec::new();
        for _i in 0..300 {
            let mut row: Vec<i64> = Vec::new();
            for _j in 0..300 {
                row.push(1 + next_random(&mut seed) % 2500);
            }
            grid.push(row);
        }
        let ans = zigzag_traversal(&grid);
        check = (check * 131 + ans.len() as i64) % 1000000007;
        for v in &ans {
            check = (check * 131 + v) % 1000000007;
        }
    }
    println!("60 grids: checksum {}", check);
}
