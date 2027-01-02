// Bench for LeetCode #3733: the star
// arm on 200 cases generated in the
// loop, each a 40x40 grid with values
// in 0..2, from the LCG seeded 3733
// (state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536, cell = draw % 3, row-major),
// continuing across cases. Each case
// runs the directional DP tables over
// (direction, turned, length parity);
// generation is inside the timed
// region for every implementation.
// The sink folds each answer with
// fold(check, ans) = ((check * 131 +
// ans) % 1000000007 + 1000000007) %
// 1000000007 and prints "200 cases:
// checksum N".

fn len_of_v_diagonal(grid: &[Vec<i64>]) -> i64 {
    let n = grid.len() as i64;
    if n == 0 {
        return 0;
    }
    let m = grid[0].len() as i64;
    if m == 0 {
        return 0;
    }
    let drs: [i64; 4] = [1, 1, -1, -1];
    let dcs: [i64; 4] = [1, -1, -1, 1];
    let nm = n * m;
    let mut tab = vec![0i64; (16 * nm) as usize];
    let mut ans: i64 = 0;
    for turned in 0..2i64 {
        for d in 0..4i64 {
            let dr = drs[d as usize];
            let dc = dcs[d as usize];
            for ti in 0..n {
                let i = if dr < 0 { n - 1 - ti } else { ti };
                for tj in 0..m {
                    let j = if dc < 0 { m - 1 - tj } else { tj };
                    let v = grid[i as usize][j as usize];
                    if turned == 0 && v == 1 {
                        let base = ((d * 2) * 2 + 1) * nm;
                        tab[(base + i * m + j) as usize] = 1;
                        if ans < 1 {
                            ans = 1;
                        }
                    } else if v != 1 {
                        let qi = i - dr;
                        let qj = j - dc;
                        if qi >= 0 && qi < n && qj >= 0 && qj < m {
                            let p: i64 = if v == 2 { 1 } else { 0 };
                            let mut cand: i64;
                            if turned == 0 {
                                let base = ((d * 2) * 2 + p) * nm;
                                cand = tab[(base + qi * m + qj) as usize];
                            } else {
                                let base = ((d * 2 + 1) * 2 + p) * nm;
                                cand = tab[(base + qi * m + qj) as usize];
                                let prev_d = (d + 3) % 4;
                                let base2 = ((prev_d * 2) * 2 + p) * nm;
                                let other =
                                    tab[(base2 + qi * m + qj) as usize];
                                if other > cand {
                                    cand = other;
                                }
                            }
                            if cand > 0 {
                                let base =
                                    ((d * 2 + turned) * 2 + (1 - p)) * nm;
                                tab[(base + i * m + j) as usize] = cand + 1;
                                if cand + 1 > ans {
                                    ans = cand + 1;
                                }
                            }
                        }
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
    let mut seed: i64 = 3733;
    let mut check: i64 = 0;
    for _case in 0..200 {
        let mut grid: Vec<Vec<i64>> = Vec::new();
        for _i in 0..40 {
            let mut row: Vec<i64> = Vec::new();
            for _j in 0..40 {
                row.push(next_random(&mut seed) % 3);
            }
            grid.push(row);
        }
        check = ((check * 131 + len_of_v_diagonal(&grid))
            % 1000000007
            + 1000000007)
            % 1000000007;
    }
    println!("200 cases: checksum {}", check);
}
