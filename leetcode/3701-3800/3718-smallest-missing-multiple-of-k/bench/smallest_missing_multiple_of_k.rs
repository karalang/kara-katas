// Bench for LeetCode #3718: the star
// arm on 6000 cases generated in the
// loop, each 100 values in 1..100 and a
// k in 1..20 from the LCG seeded 3718
// (state = (state * 1103515245 + 12345)
// % 2147483648, draw = state / 65536),
// continuing across cases; k is drawn
// after the values. Each case builds a
// Set of the values and walks the
// multiples of k to the first missing
// one; generation is inside the timed
// region for every implementation. The
// sink folds each answer with
// fold(check, ans) = (check * 131 + ans)
// % 1000000007 and prints
// "6000 cases: checksum N".
//
use std::collections::HashSet;

fn smallest_missing_multiple(
        nums: &[i64], k: i64) -> i64 {
    let mut seen: HashSet<i64> =
        HashSet::new();
    for x in nums.iter() {
        seen.insert(*x);
    }
    let mut m = k;
    while seen.contains(&m) {
        m += k;
    }
    m
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3718;
    let mut check: i64 = 0;
    for _case in 0..6000 {
        let mut nums: Vec<i64> = Vec::new();
        for _t in 0..100 {
            nums.push(
                1 + next_random(&mut seed) % 100);
        }
        let k = 1 + next_random(&mut seed) % 20;
        check = (check * 131
            + smallest_missing_multiple(
                &nums, k)) % 1000000007;
    }
    println!("6000 cases: checksum {}", check);
}
