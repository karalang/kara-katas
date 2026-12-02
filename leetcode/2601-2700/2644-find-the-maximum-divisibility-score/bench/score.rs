// LeetCode #2644: Find the Maximum Divisibility Score -- the ★ arm in
// Rust, benched: each divisor's score counted over the numbers, a divisor
// kept when its score is larger, or equal and the divisor smaller, and
// the same workload as score.kara.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn number(seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    (hi * 32768 + next_random(seed)) % 1000000000 + 1
}

fn max_div_score(nums: &[i64], divisors: &[i64]) -> i64 {
    let mut best_d = divisors[0];
    let mut best = -1;
    for &d in divisors {
        let mut score = 0;
        for &x in nums {
            if x % d == 0 {
                score += 1;
            }
        }
        if score > best || (score == best && d < best_d) {
            best_d = d;
            best = score;
        }
    }
    best_d
}

fn main() {
    let n = 1000usize;
    let mut seed = 2644i64;
    let mut nums: Vec<i64> = (0..n).map(|_| number(&mut seed)).collect();
    let mut divisors: Vec<i64> = (0..n).map(|_| next_random(&mut seed) % 200 + 2).collect();
    let mut check: i64 = 0;
    for pass in 0..200i64 {
        for _ in 0..10 {
            let i = (next_random(&mut seed) % n as i64) as usize;
            nums[i] = number(&mut seed);
            let j = (next_random(&mut seed) % n as i64) as usize;
            divisors[j] = next_random(&mut seed) % 200 + 2;
        }
        let a = max_div_score(&nums, &divisors);
        check = (check * 1009 + a + pass) % 1000000007;
    }
    println!("200 passes over 1000 numbers and 1000 divisors: checksum {}", check);
}
