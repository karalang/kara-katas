// LeetCode #2903: Find Indices With Index and Value Difference I -- the
// bench's Rust mirror (see indices.kara).

fn find_indices(nums: &[i64], index_difference: i64, value_difference: i64) -> [i64; 2] {
    let n = nums.len() as i64;
    for i in 0..n {
        for j in i + index_difference..n {
            if (nums[i as usize] - nums[j as usize]).abs() >= value_difference {
                return [i, j];
            }
        }
    }
    [-1, -1]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds, n) = (100000, 20, 100i64);
    let mut seed = 2903i64;
    let mut cases: Vec<(Vec<i64>, i64, i64)> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..n).map(|_| next_random(&mut seed) % 51).collect();
        let d = next_random(&mut seed) % (n + 1);
        let v = next_random(&mut seed) % 51;
        cases.push((nums, d, v));
    }
    let mut found = 0i64;
    let mut check = 0i64;
    for round in 0..rounds {
        for (nums, d, v) in cases.iter() {
            let pair = find_indices(nums, *d, *v);
            if pair[0] >= 0 {
                found += 1;
            }
            check = (check * 31 + (pair[0] + 1) * 101 + pair[1] + 1 + round) % 1000000007;
        }
    }
    println!("{count} cases of {n}, {rounds} rounds: {found} pairs found, checksum {check}");
}
