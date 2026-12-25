// Bench for LeetCode #3619: the
// star arm on 50 queries, each a
// 250x400 grid (100000 cells,
// the constraint ceiling)
// generated in the loop from the
// LCG seeded 3619 -- state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state /
// 65536 -- continuing across
// queries. Each cell draws once:
// water when draw % 5 < 2,
// otherwise 1 + (draw / 5) %
// 1000000, so about three fifths
// of the grid is land in large
// islands with values across the
// whole constraint range. Then k
// is one more draw, 1 + draw %
// 97. Generation is inside the
// timed region for every
// implementation. The sink folds
// every answer as check = (check
// * 131 + ans + 1) % 1000000007
// and prints "50 cases: checksum
// N".

fn count_islands(grid: &[Vec<i64>], k: i64) -> i64 {
    let m = grid.len() as i64;
    let n = grid[0].len() as i64;
    let dirs: [(i64, i64); 4] =
        [(-1, 0), (1, 0), (0, -1), (0, 1)];
    let mut seen: Vec<bool> =
        vec![false; (m * n) as usize];
    let mut ans: i64 = 0;
    for i in 0..m {
        for j in 0..n {
            if grid[i as usize][j as usize] <= 0
                || seen[(i * n + j) as usize]
            {
                continue;
            }
            let mut sum_mod: i64 = 0;
            let mut stack: Vec<i64> = vec![i * n + j];
            seen[(i * n + j) as usize] = true;
            while let Some(cur) = stack.pop() {
                let x = cur / n;
                let y = cur % n;
                sum_mod = (sum_mod
                    + grid[x as usize][y as usize] % k)
                    % k;
                for d in dirs {
                    let a = x + d.0;
                    let b = y + d.1;
                    if a >= 0 && a < m && b >= 0
                        && b < n
                        && grid[a as usize]
                            [b as usize] > 0
                        && !seen[(a * n + b) as usize]
                    {
                        seen[(a * n + b) as usize] =
                            true;
                        stack.push(a * n + b);
                    }
                }
            }
            if sum_mod == 0 {
                ans += 1;
            }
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
    let mut state: i64 = 3619;
    let mut check: i64 = 0;
    for _q in 0..50 {
        let mut grid: Vec<Vec<i64>> =
            Vec::with_capacity(250);
        for _i in 0..250 {
            let mut row: Vec<i64> =
                Vec::with_capacity(400);
            for _j in 0..400 {
                let r = next_random(&mut state);
                if r % 5 < 2 {
                    row.push(0);
                } else {
                    row.push(1 + (r / 5) % 1000000);
                }
            }
            grid.push(row);
        }
        let k = 1 + next_random(&mut state) % 97;
        check = (check * 131
            + count_islands(&grid, k) + 1)
            % 1000000007;
    }
    println!("50 cases: checksum {}", check);
}
