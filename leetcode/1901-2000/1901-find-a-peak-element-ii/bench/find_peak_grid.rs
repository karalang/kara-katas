// LeetCode #1901: Find a Peak Element II --
// the bench in Rust: the ★ arm over 100000 calls on 20 grids of 500 by
// 500, each row 200 above the one before it or, in every second grid,
// below it, built once, each call's grid drawn from the checksum so far.
// Each call is handed the grid itself, not a copy.

fn find_peak_grid(mat: &[Vec<i64>]) -> Vec<i64> {
    let mut lo = 0;
    let mut hi = mat.len() - 1;
    loop {
        let mid = (lo + hi) / 2;
        let row = &mat[mid];
        let mut j = 0;
        for k in 1..row.len() {
            if row[k] > row[j] {
                j = k;
            }
        }
        if mid > lo && mat[mid - 1][j] > row[j] {
            hi = mid - 1;
        } else if mid < hi && mat[mid + 1][j] > row[j] {
            lo = mid + 1;
        } else {
            return vec![mid as i64, j as i64];
        }
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1901i64;
    let mut grids: Vec<Vec<Vec<i64>>> = Vec::new();
    for g in 0..20 {
        let mut mat: Vec<Vec<i64>> = Vec::new();
        for i in 0..500 {
            let mut row: Vec<i64> = Vec::new();
            let base = if g % 2 == 0 { i } else { 499 - i } as i64 * 200;
            for j in 0..500 {
                let mut v = base + 1 + next_random(&mut seed) % 199;
                while (i > 0 && mat[i - 1][j] == v) || (j > 0 && row[j - 1] == v) {
                    v = base + 1 + next_random(&mut seed) % 199;
                }
                row.push(v);
            }
            mat.push(row);
        }
        grids.push(mat);
    }
    let mut check: i64 = 0;
    for call in 0..100000i64 {
        let p = find_peak_grid(&grids[((check * 7 + call) % 20) as usize]);
        check = (check * 31 + p[0] * 500 + p[1]) % 1000000007;
    }
    println!("100000 calls: checksum {}", check);
}
