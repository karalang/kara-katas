// LeetCode #2574: Left and Right Sum Differences -- the ★ arm's one walk
// against the total, benched; mirrors diff.kara.

const MOD: i64 = 1000000007;

fn left_right_difference(nums: &[i64]) -> Vec<i64> {
    let total: i64 = nums.iter().sum();
    let mut left = 0;
    let mut answer = Vec::new();
    for &x in nums {
        let right = total - left - x;
        answer.push((left - right).abs());
        left += x;
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 2574;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..100 {
        arrays.push((0..2000).map(|_| next_random(&mut seed) % 30000 + 1).collect());
    }
    let count = arrays.len();
    let mut check: i64 = 0;
    for pass in 0..300i64 {
        for a in 0..count {
            let at = (next_random(&mut seed) % 2000) as usize;
            arrays[a][at] = next_random(&mut seed) % 30000 + 1;
        }
        let start = (check % count as i64) as usize;
        for i in 0..count {
            let answer = left_right_difference(&arrays[(start + i) % count]);
            let sum: i64 = answer.iter().sum();
            check = (check * 31 + sum % MOD + pass) % MOD;
        }
    }
    println!("300 passes over 100 arrays of 2000 numbers: checksum {}", check);
}
