// LeetCode #3079 bench -- the ★ arm: each value's digits peeled off,
// the largest times the repunit of as many ones as digits.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn sum_of_encrypted_int(nums: &[i64]) -> i64 {
    let mut sum = 0;
    for x in nums.iter() {
        let mut rest = *x;
        let mut largest = 0;
        let mut ones = 0;
        while rest > 0 {
            largest = largest.max(rest % 10);
            ones = ones * 10 + 1;
            rest /= 10;
        }
        sum += largest * ones;
    }
    sum
}

fn main() {
    let (count, size, rounds) = (200, 1000, 25);
    let mut seed = 3079;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        cases.push((0..size).map(|_| 1 + (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 1000000000).collect());
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for nums in cases.iter() {
            check = (check * 31 + sum_of_encrypted_int(nums) % 1000000007 + round) % 1000000007;
        }
    }
    println!("{} arrays of {} values up to 10^9, {} rounds: checksum {}", count, size, rounds, check);
}
