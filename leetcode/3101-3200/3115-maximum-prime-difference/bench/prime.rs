// LeetCode #3115 bench -- the ★ arm: a sieve up to 100, then the first
// prime from the left and the first from the right.

fn maximum_prime_difference(nums: &[i64]) -> i64 {
    let mut prime = vec![true; 101];
    prime[0] = false;
    prime[1] = false;
    for p in 2..=10 {
        if prime[p] {
            let mut m = p * p;
            while m <= 100 {
                prime[m] = false;
                m += p;
            }
        }
    }
    let mut first = 0;
    while !prime[nums[first] as usize] {
        first += 1;
    }
    let mut last = nums.len() - 1;
    while !prime[nums[last] as usize] {
        last -= 1;
    }
    (last - first) as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n) = (30, 500000);
    let mut seed = 3115;
    // the first and last two fifths hold no prime, so each scan walks
    // two fifths of the array; the middle fifth is any value from 1 to 100
    let cases: Vec<Vec<i64>> = (0..count)
        .map(|_| {
            (0..n)
                .map(|i| if i < 2 * n / 5 || i >= 3 * n / 5 { [1, 4, 6, 8, 9, 10][(next_random(&mut seed) % 6) as usize] } else { 1 + next_random(&mut seed) % 100 })
                .collect()
        })
        .collect();
    let mut check = 0;
    for nums in &cases {
        check = (check * 31 + maximum_prime_difference(nums)) % 1000000007;
    }
    println!("{} arrays of {} values: checksum {}", count, n, check);
}
