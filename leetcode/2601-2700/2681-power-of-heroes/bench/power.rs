// LeetCode #2681: Power of Heroes -- benchmark. The ★ arm's sum: the
// strengths sorted, and one pass carrying the sum of the weakest that
// each strength can end, doubled at each step. The same workload as
// power.kara.

const MOD: i64 = 1000000007;

fn sum_of_power(nums: &[i64]) -> i64 {
    let mut sorted = nums.to_vec();
    sorted.sort();
    let mut total = 0;
    let mut s = 0;
    for &x in sorted.iter() {
        total = (total + x * x % MOD * ((x + s) % MOD)) % MOD;
        s = (2 * s + x) % MOD;
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn place(seed: &mut i64, n: i64) -> i64 {
    let a = next_random(seed);
    let b = next_random(seed);
    (a * 32768 + b) % n
}

fn main() {
    let n = 200000;
    let mut seed = 2681;
    let mut nums: Vec<i64> = Vec::new();
    for _ in 0..n {
        nums.push(place(&mut seed, 1000000000) + 1);
    }
    let mut check = 0i64;
    for pass in 0..40 {
        for _ in 0..1000 {
            let i = place(&mut seed, n) as usize;
            nums[i] = place(&mut seed, 1000000000) + 1;
        }
        check = (check * 1009 + sum_of_power(&nums) + pass) % MOD;
    }
    println!("40 passes over 200000 strengths: checksum {}", check);
}
