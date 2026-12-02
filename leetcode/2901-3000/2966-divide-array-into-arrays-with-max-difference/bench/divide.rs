// LeetCode #2966: Divide Array Into Arrays With Max Difference -- Rust
// mirror of divide.kara (★): sorted, then cut into threes in order,
// failing if some three neighbours spread more than k.

fn divide_array(nums: &[i64], k: i64) -> Vec<Vec<i64>> {
    let mut sorted = nums.to_vec();
    sorted.sort();
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    let mut i = 0;
    while i < sorted.len() {
        if sorted[i + 2] - sorted[i] > k {
            return Vec::new();
        }
        arrays.push(sorted[i..i + 3].to_vec());
        i += 3;
    }
    arrays
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn fold(arrays: &[Vec<i64>]) -> i64 {
    let mut check = arrays.len() as i64;
    for a in arrays {
        for &x in a {
            check = (check * 31 + x) % 1000000007;
        }
    }
    check
}

fn main() {
    let (count, rounds) = (2000, 5i64);
    let mut seed = 2966i64;
    let mut cases: Vec<(Vec<i64>, i64)> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..999).map(|_| 1 + next_random(&mut seed) % 300).collect();
        let k = next_random(&mut seed) % 6;
        cases.push((nums, k));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (nums, k) in cases.iter() {
            check = (check * 31 + fold(&divide_array(nums, *k)) + round) % 1000000007;
        }
    }
    println!("{count} arrays of 999 numbers, {rounds} rounds: checksum {check}");
}
