// LeetCode #2556 bench, Rust: the ★ arm (two greedy walks, the first
// zeroing its cells) over 30 grids of 300 by 300, 40 passes.

const SIZE: usize = 300;

fn walk(grid: &mut Vec<Vec<i64>>, i: usize, j: usize) -> bool {
    let (m, n) = (grid.len(), grid[0].len());
    if i == m - 1 && j == n - 1 {
        return true;
    }
    grid[i][j] = 0;
    (i + 1 < m && grid[i + 1][j] == 1 && walk(grid, i + 1, j))
        || (j + 1 < n && grid[i][j + 1] == 1 && walk(grid, i, j + 1))
}

fn is_possible_to_cut_path(grid: &[Vec<i64>]) -> bool {
    let mut grid = grid.to_vec();
    !walk(&mut grid, 0, 0) || !walk(&mut grid, 0, 0)
}

fn main() {
    let mut seed: i64 = 2556;
    let mut next_random = || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    let mut grids: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..30 {
        let mut grid: Vec<Vec<i64>> = (0..SIZE)
            .map(|_| (0..SIZE).map(|_| if next_random() % 100 < 92 { 1 } else { 0 }).collect())
            .collect();
        grid[0][0] = 1;
        grid[SIZE - 1][SIZE - 1] = 1;
        grids.push(grid);
    }
    let n = grids.len() as i64;
    let size = SIZE as i64;
    let mut check: i64 = 0;
    for pass in 0..40 {
        for g in 0..grids.len() {
            for _ in 0..SIZE / 4 {
                let i = next_random() % size;
                let j = next_random() % size;
                if 0 < i + j && i + j < 2 * size - 2 {
                    grids[g][i as usize][j as usize] = 0;
                }
            }
        }
        let start = check % n;
        for i in 0..n {
            let a = is_possible_to_cut_path(&grids[((start + i) % n) as usize]);
            check = (check * 31 + if a { 2 } else { 1 } + pass) % 1000000007;
        }
    }
    println!("40 passes over 30 grids of 300 by 300: checksum {check}");
}
