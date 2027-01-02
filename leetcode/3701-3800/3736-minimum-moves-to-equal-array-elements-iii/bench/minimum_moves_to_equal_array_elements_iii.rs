// Bench for LeetCode #3736: the star
// arm on 1000 cases generated in the
// loop, each an array of length 5000
// -- deliberately beyond the n <= 100
// constraint, for timing, since at
// constraint scale the closed form is
// too fast to measure -- with values
// uniform in 1..100 from the LCG
// seeded 3736 (state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536), continuing
// across cases. Each case runs the
// closed form max * n - sum;
// generation is inside the timed
// region for every implementation.
// The sink folds each answer with
// fold(check, ans) = ((check * 131 +
// ans) % 1000000007 + 1000000007) %
// 1000000007 and prints "1000 cases:
// checksum N".

fn min_moves(nums: &[i64]) -> i64 {
    if nums.is_empty() {
        return 0;
    }
    let mx = nums.iter().max().unwrap();
    *mx * nums.len() as i64
        - nums.iter().sum::<i64>()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3736;
    let mut check: i64 = 0;
    for _case in 0..1000 {
        let mut nums: Vec<i64> =
            Vec::with_capacity(5000);
        for _i in 0..5000 {
            nums.push(
                1 + next_random(&mut seed) % 100);
        }
        check = ((check * 131
            + min_moves(&nums)) % 1000000007
            + 1000000007) % 1000000007;
    }
    println!("1000 cases: checksum {}",
        check);
}
