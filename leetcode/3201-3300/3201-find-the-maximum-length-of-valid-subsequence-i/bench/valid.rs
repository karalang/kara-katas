// Mirror of valid.kara (the ★ arm) and its bench.

fn maximum_length(nums: &[i64]) -> i64 {
    let evens = nums.iter().filter(|&&v| v % 2 == 0).count() as i64;
    let odds = nums.len() as i64 - evens;
    let mut alternating = 1;
    for i in 1..nums.len() {
        if nums[i] % 2 != nums[i - 1] % 2 {
            alternating += 1;
        }
    }
    evens.max(odds).max(alternating)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3201;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..20 {
        let nums: Vec<i64> = (0..200000).map(|_| 1 + (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 10000000).collect();
        arrays.push(nums);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..5 {
        for nums in arrays.iter() {
            let length = maximum_length(nums);
            total += length;
            check = (check * 31 + length) % 1000000007;
        }
    }
    println!("20 arrays of 200000 values, 5 rounds: length sum {}, checksum {}", total, check);
}
