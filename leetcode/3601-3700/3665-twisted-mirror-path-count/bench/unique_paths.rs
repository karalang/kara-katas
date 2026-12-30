// Bench for LeetCode #3665: the star
// arm on 100 cases generated in the
// loop. Each case is a 100x100 binary
// grid with cell values drawn from the
// LCG seeded 3665 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- a cell a
// mirror when draw % 3 == 0, row by
// row, continuing across cases, with
// the start and destination corners
// cleared after drawing. Every case
// runs the full push sweep over both
// entry tables; there is no early exit,
// so every case does the full work
// whether or not many paths survive.
// Generation is inside the timed region
// for every implementation. The sink
// folds every answer as check = (check
// * 131 + ans) % 1000000007 and prints
// "100 cases: checksum N".

fn unique_paths(grid: &Vec<Vec<i64>>) -> i64 {
    if grid.len() == 0 || grid[0].len() == 0 {
        return 0;
    }
    let m = grid.len();
    let n = grid[0].len();
    if grid[0][0] == 1 || grid[m - 1][n - 1] == 1 {
        return 0;
    }
    if m == 1 && n == 1 {
        return 1;
    }
    let mut right: Vec<i64> = vec![0; m * n];
    let mut down: Vec<i64> = vec![0; m * n];
    if n > 1 {
        right[1] = 1;
    }
    if m > 1 {
        down[n] = 1;
    }
    for i in 0..m {
        for j in 0..n {
            if i == 0 && j == 0 {
                continue;
            }
            let idx = i * n + j;
            if grid[i][j] == 1 {
                if i + 1 < m {
                    down[idx + n] = (down[idx + n]
                        + right[idx]) % 1000000007;
                }
                if j + 1 < n {
                    right[idx + 1] = (right[idx + 1]
                        + down[idx]) % 1000000007;
                }
            } else {
                let ways = (right[idx] + down[idx])
                    % 1000000007;
                if j + 1 < n {
                    right[idx + 1] = (right[idx + 1]
                        + ways) % 1000000007;
                }
                if i + 1 < m {
                    down[idx + n] = (down[idx + n]
                        + ways) % 1000000007;
                }
            }
        }
    }
    (right[m * n - 1] + down[m * n - 1])
        % 1000000007
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3665;
    let mut check: i64 = 0;
    for _case in 0..100 {
        let mut grid: Vec<Vec<i64>> = Vec::new();
        for _i in 0..100 {
            let mut row: Vec<i64> = Vec::new();
            for _j in 0..100 {
                if next_random(&mut state) % 3 == 0 {
                    row.push(1);
                } else {
                    row.push(0);
                }
            }
            grid.push(row);
        }
        grid[0][0] = 0;
        grid[99][99] = 0;
        let ans = unique_paths(&grid);
        check = (check * 131 + ans) % 1000000007;
    }
    println!("100 cases: checksum {}", check);
}
