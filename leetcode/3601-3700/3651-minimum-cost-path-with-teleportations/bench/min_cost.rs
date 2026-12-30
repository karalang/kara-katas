// Bench for LeetCode #3651: the star
// arm on 60 cases generated in the
// loop. Each case is an 80x80 grid --
// the constraint ceiling -- with k = 10
// teleports, cell values drawn from the
// LCG seeded 3651 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- as draw %
// 10000, row by row, continuing across
// cases. Every case sorts the 6400
// cells by value once, then runs eleven
// layers (the no-teleport layer and one
// per teleport), each a
// descending-value teleport sweep plus
// a row-major relaxation sweep; there
// is no early exit, so every case does
// the full work whether or not a
// teleport happens to reach the
// destination for free. Generation is
// inside the timed region for every
// implementation. The sink folds every
// answer as check = (check * 131 + ans)
// % 1000000007 and prints "60 cases:
// checksum N".

fn relax(grid: &[Vec<i64>], dp: &mut [i64]) {
    let m = grid.len();
    let n = grid[0].len();
    for i in 0..m {
        for j in 0..n {
            if i == 0 && j == 0 {
                continue;
            }
            let idx = i * n + j;
            let mut best: i64 = 4000000000;
            if i > 0 && dp[idx - n] < best {
                best = dp[idx - n];
            }
            if j > 0 && dp[idx - 1] < best {
                best = dp[idx - 1];
            }
            if best < 4000000000
                && best + grid[i][j] < dp[idx]
            {
                dp[idx] = best + grid[i][j];
            }
        }
    }
}

fn min_cost(grid: &[Vec<i64>], k: i64) -> i64 {
    if grid.is_empty() || grid[0].is_empty() {
        return -1;
    }
    let m = grid.len();
    let n = grid[0].len();
    let teleports = if k < 0 { 0 } else { k };
    let mut cells: Vec<(i64, i64)> = Vec::new();
    for i in 0..m {
        for j in 0..n {
            cells.push((grid[i][j],
                (i * n + j) as i64));
        }
    }
    cells.sort();
    let mut dp: Vec<i64> =
        vec![4000000000; m * n];
    dp[0] = 0;
    relax(grid, &mut dp);
    let mut ans = dp[m * n - 1];
    for _t in 0..teleports {
        let mut ndp: Vec<i64> =
            vec![4000000000; m * n];
        let mut best: i64 = 4000000000;
        let mut p = cells.len();
        while p > 0 {
            let mut q = p - 1;
            while q > 0
                && cells[q - 1].0
                    == cells[p - 1].0
            {
                q -= 1;
            }
            for r in q..p {
                let idx = cells[r].1 as usize;
                if dp[idx] < best {
                    best = dp[idx];
                }
            }
            for r in q..p {
                ndp[cells[r].1 as usize] = best;
            }
            p = q;
        }
        relax(grid, &mut ndp);
        dp = ndp;
        if dp[m * n - 1] < ans {
            ans = dp[m * n - 1];
        }
    }
    ans
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3651;
    let mut check: i64 = 0;
    for _case in 0..60 {
        let mut grid: Vec<Vec<i64>> = Vec::new();
        for _i in 0..80 {
            let mut row: Vec<i64> = Vec::new();
            for _j in 0..80 {
                row.push(next_random(&mut state)
                    % 10000);
            }
            grid.push(row);
        }
        let ans = min_cost(&grid, 10);
        check = (check * 131 + ans) % 1000000007;
    }
    println!("60 cases: checksum {}", check);
}
