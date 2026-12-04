// LeetCode #3334 -- the bench in Rust, the ★ arm: the gcd and the lcm of
// every prefix and of every suffix, so that taking out the number at `i`
// leaves the gcd of the prefix before it with the suffix after it, and
// the same for the lcm.

fn gcd(a: i64, b: i64) -> i64 {
    if b == 0 { a } else { gcd(b, a % b) }
}

fn lcm(a: i64, b: i64) -> i64 {
    a / gcd(a, b) * b
}

fn max_score(nums: &Vec<i64>) -> i64 {
    let n = nums.len();
    let mut prefix_gcd: Vec<i64> = vec![0; n + 1];
    let mut prefix_lcm: Vec<i64> = vec![1; n + 1];
    for i in 0..n {
        prefix_gcd[i + 1] = gcd(prefix_gcd[i], nums[i]);
        prefix_lcm[i + 1] = lcm(prefix_lcm[i], nums[i]);
    }
    let mut suffix_gcd: Vec<i64> = vec![0; n + 1];
    let mut suffix_lcm: Vec<i64> = vec![1; n + 1];
    for i in (0..n).rev() {
        suffix_gcd[i] = gcd(suffix_gcd[i + 1], nums[i]);
        suffix_lcm[i] = lcm(suffix_lcm[i + 1], nums[i]);
    }
    let mut best = prefix_gcd[n] * prefix_lcm[n];
    for i in 0..n {
        let g = gcd(prefix_gcd[i], suffix_gcd[i + 1]);
        let l = lcm(prefix_lcm[i], suffix_lcm[i + 1]);
        best = best.max(g * l);
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 60000 arrays of 100 numbers, the constraints' most, all drawn
    // before any is answered: each a base of 1 to 6 times 1 to a top that
    // keeps it at most 30
    let mut seed: i64 = 3334;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..60000 {
        let base = 1 + next_random(&mut seed) % 6;
        let top = 1 + next_random(&mut seed) % (30 / base);
        arrays.push((0..100).map(|_| base * (1 + next_random(&mut seed) % top)).collect());
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for nums in &arrays {
        let score = max_score(nums);
        total += score;
        check = (check * 31 + score) % 1000000007;
    }
    println!("{} arrays of 100 numbers: sum {}, checksum {}", arrays.len(), total, check);
}
