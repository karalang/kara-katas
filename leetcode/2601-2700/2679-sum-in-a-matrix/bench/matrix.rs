// LeetCode #2679: Sum in a Matrix -- benchmark. The ★ arm's sum: a copy
// of each row sorted, and the largest of each column of the sorted rows
// added. The same workload as matrix.kara.

fn matrix_sum(nums: &[Vec<i64>]) -> i64 {
    let mut rows = nums.to_vec();
    for row in rows.iter_mut() {
        row.sort();
    }
    let mut score = 0;
    for c in 0..rows[0].len() {
        let mut largest = 0;
        for row in rows.iter() {
            largest = largest.max(row[c]);
        }
        score += largest;
    }
    score
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let m = 300;
    let n = 500;
    let mut seed = 2679;
    let mut nums: Vec<Vec<i64>> = Vec::new();
    for _ in 0..m {
        let mut row = Vec::new();
        for _ in 0..n {
            row.push(next_random(&mut seed) % 1001);
        }
        nums.push(row);
    }
    let mut check = 0i64;
    for pass in 0..150 {
        for _ in 0..1000 {
            let r = (next_random(&mut seed) % m) as usize;
            let c = (next_random(&mut seed) % n) as usize;
            nums[r][c] = next_random(&mut seed) % 1001;
        }
        check = (check * 1009 + matrix_sum(&nums) + pass) % 1000000007;
    }
    println!("150 passes over a 300 by 500 matrix: checksum {}", check);
}
