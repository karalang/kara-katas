// LeetCode #2971: Find Polygon With the Largest Perimeter -- Rust mirror
// of polygon.kara (★): sorted rising, the numbers before each one
// summed; the last side they add up to more than gives the largest
// perimeter.

fn largest_perimeter(nums: &[i64]) -> i64 {
    let mut sorted = nums.to_vec();
    sorted.sort();
    let (mut before, mut best) = (0i64, -1i64);
    for &x in &sorted {
        if before > x {
            best = before + x;
        }
        before += x;
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (2000, 5i64);
    let mut seed = 2971i64;
    let cases: Vec<Vec<i64>> = (0..count)
        .map(|_| {
            (0..1000)
                .map(|_| 1 + (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 1000000000)
                .collect()
        })
        .collect();
    let mut check = 0i64;
    for round in 0..rounds {
        for nums in cases.iter() {
            check = (check * 31 + largest_perimeter(nums) % 1000000007 + round) % 1000000007;
        }
    }
    println!("{count} lists of 1000 numbers, {rounds} rounds: checksum {check}");
}
