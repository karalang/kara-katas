// Mirror of average.kara (the ★ arm) and its bench.

fn minimum_average(nums: &[i64]) -> f64 {
    let mut sorted = nums.to_vec();
    sorted.sort();
    let n = sorted.len();
    let mut least = f64::INFINITY;
    for i in 0..n / 2 {
        let average = (sorted[i] + sorted[n - 1 - i]) as f64 / 2.0;
        least = least.min(average);
    }
    least
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3194;
    let arrays: Vec<Vec<i64>> = (0..2000).map(|_| (0..50).map(|_| 1 + next_random(&mut seed) % 50).collect()).collect();
    let mut total = 0.0f64;
    let mut check: i64 = 0;
    for _ in 0..500 {
        for nums in arrays.iter() {
            let average = minimum_average(nums);
            total += average;
            check = (check * 31 + (2.0 * average) as i64) % 1000000007;
        }
    }
    println!("2000 arrays of 50 values, 500 rounds: average sum {:?}, checksum {}", total, check);
}
