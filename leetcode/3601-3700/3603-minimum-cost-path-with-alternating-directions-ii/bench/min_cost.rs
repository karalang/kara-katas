// Bench for LeetCode #3603: the star arm
// on 40 cases generated in the loop. Each
// case is a 316x316 grid (99856 cells,
// inside the m * n <= 10^5 constraint)
// whose wait costs are drawn row-major
// from the LCG seeded 3603 -- state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536, wait =
// draw % 100000 -- continuing across
// cases. Generation is inside the timed
// region for every implementation. The
// sink folds every answer as check =
// (check * 131 + ans + 2) % 1000000007
// and prints "40 cases: checksum N".

fn min_cost(m: i64, n: i64,
            wait: &Vec<Vec<i64>>) -> i64 {
    if m < 1 || n < 1 || wait.len() as i64 != m {
        return -1;
    }
    for i in 0..m {
        if wait[i as usize].len() as i64 != n {
            return -1;
        }
    }
    let inf: i64 = 1000000000000;
    let mut dp: Vec<i64> =
        vec![inf; n as usize];
    for i in 0..m {
        for j in 0..n {
            if i == 0 && j == 0 {
                dp[j as usize] = 1;
                continue;
            }
            let mut best = inf;
            if i > 0 {
                let w = if i == 1 && j == 0 {
                    0
                } else {
                    wait[(i - 1) as usize]
                        [j as usize]
                };
                best = best.min(
                    dp[j as usize] + w);
            }
            if j > 0 {
                let w = if i == 0 && j == 1 {
                    0
                } else {
                    wait[i as usize]
                        [(j - 1) as usize]
                };
                best = best.min(
                    dp[(j - 1) as usize] + w);
            }
            dp[j as usize] =
                best + (i + 1) * (j + 1);
        }
    }
    dp[(n - 1) as usize]
}

fn main() {
    let mut state: i64 = 3603;
    let mut check: i64 = 0;
    for _case in 0..40 {
        let mut wait: Vec<Vec<i64>> = Vec::new();
        for _i in 0..316 {
            let mut row: Vec<i64> = Vec::new();
            for _j in 0..316 {
                state = (state * 1103515245
                    + 12345) % 2147483648;
                row.push((state / 65536)
                    % 100000);
            }
            wait.push(row);
        }
        let ans = min_cost(316, 316, &wait);
        check = (check * 131 + ans + 2)
            % 1000000007;
    }
    println!("40 cases: checksum {}", check);
}
