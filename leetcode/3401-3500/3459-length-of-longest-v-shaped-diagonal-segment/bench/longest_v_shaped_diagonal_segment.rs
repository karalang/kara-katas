// LeetCode #3459 bench -- Rust: the star arm (iterative
// DP over cell, direction, turned and phase, directions
// listed clockwise so the turn from d is (d + 1) % 4) on
// 80 random 120x120 grids from the LCG: each cell is 1
// with probability 1/5 and 2 or 0 with probability 2/5
// each, so alternating 2, 0 runs actually occur. The
// checksum folds in each answer.

const DR: [i64; 4] = [1, 1, -1, -1];
const DC: [i64; 4] = [1, -1, -1, 1];

fn len_of_v_diagonal(grid: &Vec<Vec<i64>>) -> i64 {
    if grid.is_empty() || grid[0].is_empty() {
        return 0;
    }
    let n = grid.len() as i64;
    let m = grid[0].len() as i64;
    let cells = (n * m) as usize;
    let mut dp = vec![0i64; 16 * cells];
    for turned in 0..2i64 {
        let t = 1 - turned;
        for dir in 0..4i64 {
            let cw = (dir + 1) % 4;
            for ri in 0..n {
                let r = if DR[dir as usize] > 0 { n - 1 - ri } else { ri };
                for ci in 0..m {
                    let c = if DC[dir as usize] > 0 { m - 1 - ci } else { ci };
                    for phase in 0..2i64 {
                        let expected = if phase == 0 { 2 } else { 0 };
                        if grid[r as usize][c as usize] == expected {
                            let mut best: i64 = 0;
                            let nr = r + DR[dir as usize];
                            let nc = c + DC[dir as usize];
                            if nr >= 0 && nr < n && nc >= 0 && nc < m {
                                let v = dp[(((t * 4 + dir) * 2 + (1 - phase)) as usize)
                                    * cells + (nr * m + nc) as usize];
                                if v > best { best = v; }
                            }
                            if t == 0 {
                                let tr = r + DR[cw as usize];
                                let tc = c + DC[cw as usize];
                                if tr >= 0 && tr < n && tc >= 0 && tc < m {
                                    let v = dp[(((1 * 4 + cw) * 2 + (1 - phase)) as usize)
                                        * cells + (tr * m + tc) as usize];
                                    if v > best { best = v; }
                                }
                            }
                            dp[(((t * 4 + dir) * 2 + phase) as usize) * cells
                                + (r * m + c) as usize] = 1 + best;
                        }
                    }
                }
            }
        }
    }
    let mut ans: i64 = 0;
    for r in 0..n {
        for c in 0..m {
            if grid[r as usize][c as usize] == 1 {
                if ans < 1 { ans = 1; }
                for dir in 0..4i64 {
                    let nr = r + DR[dir as usize];
                    let nc = c + DC[dir as usize];
                    if nr >= 0 && nr < n && nc >= 0 && nc < m {
                        let v = 1 + dp[(((0 * 4 + dir) * 2) as usize) * cells
                            + (nr * m + nc) as usize];
                        if v > ans { ans = v; }
                    }
                }
            }
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3459;
    let mut check: i64 = 0;
    for _ in 0..80 {
        let mut grid: Vec<Vec<i64>> = Vec::new();
        for _i in 0..120 {
            let mut row: Vec<i64> = Vec::new();
            for _j in 0..120 {
                let v = next_random(&mut seed) % 5;
                row.push(if v == 0 { 1 } else if v % 2 == 1 { 2 } else { 0 });
            }
            grid.push(row);
        }
        check = (check * 131 + len_of_v_diagonal(&grid)) % 1000000007;
    }
    println!("80 random cases: checksum {}", check);
}
