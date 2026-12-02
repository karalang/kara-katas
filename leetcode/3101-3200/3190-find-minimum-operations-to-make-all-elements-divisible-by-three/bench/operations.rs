// Mirror of operations.kara (the ★ arm) and its bench.

fn minimum_operations(nums: &[i64]) -> i64 {
    nums.iter().filter(|&&v| v % 3 != 0).count() as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3190;
    let arrays: Vec<Vec<i64>> = (0..2000).map(|_| (0..50).map(|_| 1 + next_random(&mut seed) % 50).collect()).collect();
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..1000 {
        for nums in arrays.iter() {
            let operations = minimum_operations(nums);
            total += operations;
            check = (check * 31 + operations) % 1000000007;
        }
    }
    println!("2000 arrays of 50 values, 1000 rounds: operations sum {}, checksum {}", total, check);
}
