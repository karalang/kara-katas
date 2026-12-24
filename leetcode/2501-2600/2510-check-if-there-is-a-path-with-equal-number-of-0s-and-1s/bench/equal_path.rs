// LeetCode #2510 bench -- Rust: the star arm (two-word
// bitset DP over ones counts) on 200 random 100x99 binary
// grids from the LCG -- the constraint extreme, path length
// 198 and target 99, so the hi word carries the answer bit.

fn equal_path(grid: &[Vec<i64>]) -> bool {
    let m = grid.len();
    if m == 0 {
        return false;
    }
    let n = grid[0].len();
    let cells = (m + n - 1) as i64;
    if cells % 2 != 0 {
        return false;
    }
    let target = cells / 2;
    let keep_lo: i64 = if target < 63 { (1 << (target + 1)) - 1 } else { -1 };
    let keep_hi: i64 = if target >= 64 { (1 << (target - 63)) - 1 } else { 0 };
    let mut dp_lo = vec![0i64; n];
    let mut dp_hi = vec![0i64; n];
    for r in 0..m {
        let mut left_lo = 0;
        let mut left_hi = 0;
        for c in 0..n {
            let mut src_lo = dp_lo[c] | left_lo;
            let mut src_hi = dp_hi[c] | left_hi;
            if r == 0 && c == 0 {
                src_lo = 1;
                src_hi = 0;
            }
            let mut mask_lo = src_lo;
            let mut mask_hi = src_hi;
            if grid[r][c] == 1 {
                mask_lo = src_lo << 1;
                mask_hi = (src_hi << 1) | ((src_lo >> 63) & 1);
            }
            mask_lo &= keep_lo;
            mask_hi &= keep_hi;
            dp_lo[c] = mask_lo;
            dp_hi[c] = mask_hi;
            left_lo = mask_lo;
            left_hi = mask_hi;
        }
    }
    if target < 64 {
        (dp_lo[n - 1] >> target) & 1 == 1
    } else {
        (dp_hi[n - 1] >> (target - 64)) & 1 == 1
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2510;
    let mut check: i64 = 0;
    for _ in 0..200 {
        let mut grid: Vec<Vec<i64>> = Vec::new();
        for _ in 0..100 {
            let mut row: Vec<i64> = Vec::new();
            for _ in 0..99 {
                row.push(next_random(&mut seed) % 2);
            }
            grid.push(row);
        }
        let got = equal_path(&grid);
        check = (check * 131 + got as i64) % 1000000007;
    }
    println!("200 random cases: checksum {}", check);
}
