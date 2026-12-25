// LeetCode #3567 bench -- Rust: the
// star arm (a sorted set per window,
// then an adjacent-gap scan stopping
// at a gap of 1) on 4 grids of 64x64
// at k = 12 generated in the loop
// from the LCG (seed 3567), entries
// -100000..=100000. The grids are
// deliberately beyond the constraint
// size (30x30) so the compiled
// mirrors run for a few hundred
// milliseconds; at 30x30 the whole
// workload would be over in
// single-digit milliseconds. Each of
// the 53x53 windows per grid inserts
// 144 values into its set. Generation
// is inside the timed region. The
// checksum folds every answer cell in
// row-major order: check = (check *
// 131 + got) % 1000000007. The sorted
// set is a BTreeSet, iterated in
// ascending order.

use std::collections::BTreeSet;

fn min_abs_diff(grid: &Vec<Vec<i64>>, k: usize)
        -> Vec<Vec<i64>> {
    let m = grid.len();
    let n = grid[0].len();
    let mut ans: Vec<Vec<i64>> = Vec::new();
    for i in 0..m - k + 1 {
        let mut row: Vec<i64> = Vec::new();
        for j in 0..n - k + 1 {
            let mut vals: BTreeSet<i64> =
                BTreeSet::new();
            for di in 0..k {
                for dj in 0..k {
                    vals.insert(grid[i + di][j + dj]);
                }
            }
            let mut best: i64 = 0;
            let mut prev: Option<i64> = None;
            for v in vals {
                if let Some(p) = prev {
                    let gap = v - p;
                    if best == 0 || gap < best {
                        best = gap;
                    }
                }
                prev = Some(v);
                if best == 1 {
                    break;
                }
            }
            row.push(best);
        }
        ans.push(row);
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3567;
    let mut check: i64 = 0;
    for _case in 0..4 {
        let mut grid: Vec<Vec<i64>> = Vec::new();
        for _i in 0..64 {
            let mut row: Vec<i64> = Vec::new();
            for _j in 0..64 {
                row.push(next_random(&mut seed)
                    % 200001 - 100000);
            }
            grid.push(row);
        }
        let ans = min_abs_diff(&grid, 12);
        for i in 0..ans.len() {
            for j in 0..ans[i].len() {
                check = (check * 131 + ans[i][j])
                    % 1000000007;
            }
        }
    }
    println!("4 cases: checksum {}", check);
}
