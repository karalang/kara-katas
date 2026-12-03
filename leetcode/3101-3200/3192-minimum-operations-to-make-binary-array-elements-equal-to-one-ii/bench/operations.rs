// Mirror of operations.kara (the ★ arm) and its bench.

fn min_operations(nums: Vec<i64>) -> i64 {
    let mut operations = 0;
    for &v in nums.iter() {
        if v ^ (operations % 2) == 0 {
            operations += 1;
        }
    }
    operations
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3192;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for t in 0..8 {
        let mut nums: Vec<i64> = Vec::new();
        let mut bit = next_random(&mut seed) % 2;
        for _ in 0..100000 {
            if next_random(&mut seed) % (t + 2) == 0 {
                bit = 1 - bit;
            }
            nums.push(bit);
        }
        arrays.push(nums);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..130 {
        for nums in arrays.iter() {
            let operations = min_operations(nums.clone());
            total += operations;
            check = (check * 31 + operations) % 1000000007;
        }
    }
    println!("8 arrays of 100000 bits, 130 rounds: operations sum {}, checksum {}", total, check);
}
