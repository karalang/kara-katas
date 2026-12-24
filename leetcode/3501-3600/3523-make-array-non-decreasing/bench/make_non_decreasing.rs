// LeetCode #3523 bench -- Rust: the star
// arm (one fold carrying the running
// maximum, counting prefix records) on
// 100 arrays of length 200000 (the
// constraint maximum) with values in
// 1..=200000 from the LCG (seed 3523).
// Generation is inside the timed region.
// The checksum folds in each array's
// answer.

fn make_non_decreasing(nums: &[i64]) -> i64 {
    let (_best, count) = nums.iter().fold(
        (0i64, 0i64),
        |(best, count), &x| {
            if x >= best {
                (x, count + 1)
            } else {
                (best, count)
            }
        },
    );
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3523;
    let mut check: i64 = 0;
    for _case in 0..100 {
        let nums: Vec<i64> = (0..200000)
            .map(|_| 1 + next_random(&mut seed) % 200000)
            .collect();
        check = (check * 131 + make_non_decreasing(&nums))
            % 1000000007;
    }
    println!("100 arrays: checksum {}", check);
}
