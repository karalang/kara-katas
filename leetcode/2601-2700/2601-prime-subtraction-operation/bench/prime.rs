// LeetCode #2601: Prime Subtraction Operation -- the ★ arm in Rust,
// benched: the same sieve and greedy and the same workload as
// prime.kara.

fn prime_sub_operation(nums: &[i64]) -> bool {
    let mut prime = vec![true; 1001];
    prime[0] = false;
    prime[1] = false;
    for i in 2..1001 {
        if prime[i] {
            for j in (i * i..1001).step_by(i) {
                prime[j] = false;
            }
        }
    }
    let mut largest_below = vec![0i64; 1002];
    for m in 1..1002 {
        largest_below[m] = if prime[m - 1] { (m - 1) as i64 } else { largest_below[m - 1] };
    }
    let mut prev = 0;
    for &x in nums {
        if x <= prev {
            return false;
        }
        prev = x - largest_below[(x - prev) as usize];
    }
    true
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 2601;
    let mut nums: Vec<i64> = Vec::new();
    let mut x = 0;
    for _ in 0..150 {
        x = (x + next_random(&mut seed) % 14 - 3).max(1).min(1000);
        nums.push(x);
    }
    let mut check: i64 = 0;
    for pass in 0..200000i64 {
        let i = (next_random(&mut seed) % 150) as usize;
        nums[i] = (nums[i] + next_random(&mut seed) % 7 - 3).max(1).min(1000);
        let answer = if prime_sub_operation(&nums) { 1 } else { 0 };
        check = (check * 31 + answer + pass) % 1000000007;
    }
    println!("200000 passes over 150 numbers: checksum {}", check);
}
