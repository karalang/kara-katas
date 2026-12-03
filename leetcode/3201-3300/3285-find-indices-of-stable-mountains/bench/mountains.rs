// LeetCode #3285 -- the bench, in Rust, the same as mountains.kara: keep
// each i from 1 on whose left neighbour is higher than the threshold.

fn stable_mountains(height: &Vec<i64>, threshold: i64) -> Vec<i64> {
    (1..height.len() as i64).filter(|&i| height[(i - 1) as usize] > threshold).collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 12000 ranges of 100 mountains from 1 to 100, the constraints'
    // most, all drawn before any is answered; each asked with every
    // threshold from 1 to 100
    let mut seed = 3285;
    let ranges: Vec<Vec<i64>> = (0..12000).map(|_| (0..100).map(|_| 1 + next_random(&mut seed) % 100).collect()).collect();
    let mut count = 0i64;
    let mut check = 0i64;
    for height in &ranges {
        for threshold in 1..101 {
            let stable = stable_mountains(height, threshold);
            count += stable.len() as i64;
            if let Some(&last) = stable.last() {
                check = (check * 31 + last) % 1000000007;
            }
        }
    }
    println!("12000 ranges, 100 thresholds: {} stable mountains, checksum {}", count, check);
}
