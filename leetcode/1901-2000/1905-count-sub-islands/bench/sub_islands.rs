// LeetCode #1905 bench -- Rust: the star arm (depth-first flood of
// each island of grid2 with an explicit stack) on 100 rounds of
// 200x200 grid pairs, each cell land with probability 1/2 from the LCG.
fn sub_islands(grid1: &[Vec<i64>], grid2: &[Vec<i64>]) -> i64 {
    let rows = grid2.len() as i64;
    let cols = grid2[0].len() as i64;
    let mut seen = vec![vec![false; cols as usize]; rows as usize];
    let steps = [(0i64, 1i64), (1, 0), (0, -1), (-1, 0)];
    let mut count: i64 = 0;
    for r in 0..rows {
        for c in 0..cols {
            if grid2[r as usize][c as usize] == 0 || seen[r as usize][c as usize] {
                continue;
            }
            let mut sub = true;
            let mut stack: Vec<(i64, i64)> = Vec::new();
            seen[r as usize][c as usize] = true;
            stack.push((r, c));
            while let Some((x, y)) = stack.pop() {
                if grid1[x as usize][y as usize] == 0 {
                    sub = false;
                }
                for (dr, dc) in steps {
                    let nr = x + dr;
                    let nc = y + dc;
                    if nr < 0 || nc < 0 || nr >= rows || nc >= cols {
                        continue;
                    }
                    if grid2[nr as usize][nc as usize] == 1 && !seen[nr as usize][nc as usize] {
                        seen[nr as usize][nc as usize] = true;
                        stack.push((nr, nc));
                    }
                }
            }
            if sub {
                count += 1;
            }
        }
    }
    count
}

fn main() {
    let mut seed: i64 = 1905;
    let mut check: i64 = 0;
    for _ in 0..100 {
        let mut grids: Vec<Vec<Vec<i64>>> = Vec::new();
        for _ in 0..2 {
            let mut grid: Vec<Vec<i64>> = Vec::new();
            for _ in 0..200 {
                let mut row: Vec<i64> = Vec::new();
                for _ in 0..200 {
                    seed = (seed * 1103515245 + 12345) % 2147483648;
                    row.push((seed / 65536) % 2);
                }
                grid.push(row);
            }
            grids.push(grid);
        }
        let got = sub_islands(&grids[0], &grids[1]);
        check = (check * 131 + got) % 1000000007;
    }
    println!("100 rounds of 200x200 grids: checksum {}", check);
}
