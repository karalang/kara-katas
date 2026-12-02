// LeetCode #2643: Row With Maximum Ones -- the ★ arm in Rust, benched:
// each row's ones counted by summing it, a row kept only when its count
// is strictly larger, and the same workload as ones.kara.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn row_and_maximum_ones(mat: &[Vec<i64>]) -> Vec<i64> {
    let mut best_row = 0;
    let mut best = -1;
    for (i, row) in mat.iter().enumerate() {
        let mut ones = 0;
        for &x in row {
            ones += x;
        }
        if ones > best {
            best_row = i as i64;
            best = ones;
        }
    }
    vec![best_row, best]
}

fn main() {
    let n = 300usize;
    let mut seed = 2643i64;
    let mut mat: Vec<Vec<i64>> = Vec::new();
    for _ in 0..n {
        let mut row = Vec::new();
        for _ in 0..n {
            row.push(next_random(&mut seed) % 2);
        }
        mat.push(row);
    }
    let mut check: i64 = 0;
    for pass in 0..15000i64 {
        for _ in 0..100 {
            let i = (next_random(&mut seed) % n as i64) as usize;
            let j = (next_random(&mut seed) % n as i64) as usize;
            mat[i][j] = 1 - mat[i][j];
        }
        let a = row_and_maximum_ones(&mat);
        check = (check * 1009 + a[0] * 401 + a[1] + pass) % 1000000007;
    }
    println!("15000 passes over a 300 by 300 grid: checksum {}", check);
}
