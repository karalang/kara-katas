// LeetCode #2610: Convert an Array Into a 2D Array With Conditions -- the
// ★ arm in Rust, benched: the k-th copy of a number goes in row k - 1,
// and the same workload as convert.kara.

fn find_matrix(nums: &[i64]) -> Vec<Vec<i64>> {
    let mut copies = vec![0usize; nums.len() + 1];
    let mut rows: Vec<Vec<i64>> = Vec::new();
    for &x in nums {
        let row = copies[x as usize];
        if row == rows.len() {
            rows.push(Vec::new());
        }
        rows[row].push(x);
        copies[x as usize] += 1;
    }
    rows
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let n: i64 = 100000;
    let mut seed: i64 = 2610;
    let mut nums: Vec<i64> = (0..n).map(|_| next_random(&mut seed) % 1000 + 1).collect();
    let mut check: i64 = 0;
    for pass in 0..100 {
        for _ in 0..10 {
            let hi = next_random(&mut seed);
            let i = ((hi * 32768 + next_random(&mut seed)) % n) as usize;
            nums[i] = next_random(&mut seed) % 1000 + 1;
        }
        let rows = find_matrix(&nums);
        check = (check * 31 + rows.len() as i64 + pass) % 1000000007;
        for row in &rows {
            check = (check * 31 + row.len() as i64 * 1001 + row[0]) % 1000000007;
        }
    }
    println!("100 passes over 100000 numbers: checksum {}", check);
}
