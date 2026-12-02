// Mirror of operations.kara (the ★ arm) and its bench.

fn min_operations(mut nums: Vec<i64>) -> i64 {
    let n = nums.len();
    let mut operations = 0;
    for i in 0..n - 2 {
        if nums[i] == 0 {
            for k in i..i + 3 {
                nums[k] ^= 1;
            }
            operations += 1;
        }
    }
    if nums[n - 2] == 1 && nums[n - 1] == 1 { operations } else { -1 }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3191;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for t in 0..8 {
        let mut nums = vec![1i64; 100000];
        for _ in 0..10000 * (t + 1) {
            let r = next_random(&mut seed) * 32768;
            let at = ((r + next_random(&mut seed)) % 99998) as usize;
            for k in at..at + 3 {
                nums[k] = 1 - nums[k];
            }
        }
        arrays.push(nums);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..80 {
        for nums in arrays.iter() {
            let operations = min_operations(nums.clone());
            total += operations;
            check = (check * 31 + operations + 1) % 1000000007;
        }
    }
    println!("8 arrays of 100000 bits, 80 rounds: operations sum {}, checksum {}", total, check);
}
