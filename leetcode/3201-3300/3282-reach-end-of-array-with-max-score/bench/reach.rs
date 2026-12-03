// LeetCode #3282 -- the bench, in Rust, the same as reach.kara: the score
// is the sum, over the first n - 1 places, of the largest value so far.

fn find_maximum_score(nums: &Vec<i64>) -> i64 {
    let mut best = 0;
    let mut score = 0;
    for &x in nums[0..nums.len() - 1].iter() {
        best = best.max(x);
        score += best;
    }
    score
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 60 arrays of 100000 values from 1 to 10^5, the constraints' most,
    // all drawn before any is answered; each answered 5 times, from
    // index 0, 1, 2, 3 and 4 on
    let mut seed = 3282;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..60 {
        arrays.push((0..100000).map(|_| 1 + (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 100000).collect());
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for nums in &arrays {
        for skip in 0..5 {
            let score = find_maximum_score(&nums[skip..].to_vec());
            total += score;
            check = (check * 31 + score) % 1000000007;
        }
    }
    println!("60 arrays of 100000 values, 5 starts: score sum {}, checksum {}", total, check);
}
