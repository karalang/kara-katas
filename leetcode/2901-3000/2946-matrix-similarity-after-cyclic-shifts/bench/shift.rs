// LeetCode #2946: Matrix Similarity After Cyclic Shifts -- Rust mirror of
// shift.kara (★): every cell compared with the cell `k` along from it.

fn are_similar(mat: &[Vec<i64>], k: i64) -> bool {
    for row in mat.iter() {
        let n = row.len() as i64;
        for j in 0..n {
            if row[j as usize] != row[((j + k) % n) as usize] {
                return false;
            }
        }
    }
    true
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let count = 10000;
    let rounds = 10;
    let mut seed = 2946;
    let mut cases: Vec<(Vec<Vec<i64>>, i64)> = Vec::new();
    for _ in 0..count {
        let mut mat = Vec::new();
        for _ in 0..25 {
            let base: Vec<i64> = (0..5).map(|_| 1 + next_random(&mut seed) % 25).collect();
            mat.push((0..25).map(|j| base[j % 5]).collect());
        }
        let k = if next_random(&mut seed) % 4 == 0 { 1 + next_random(&mut seed) % 50 } else { 5 * (1 + next_random(&mut seed) % 10) };
        cases.push((mat, k));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (mat, k) in cases.iter() {
            let same = if are_similar(mat, *k) { 1 } else { 0 };
            check = (check * 31 + same + round) % 1000000007;
        }
    }
    println!("{count} matrices of 25 x 25, {rounds} rounds: checksum {check}");
}
