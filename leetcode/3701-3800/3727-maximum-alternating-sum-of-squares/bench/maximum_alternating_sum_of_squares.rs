// Bench for LeetCode #3727: the star
// arm on 1000 cases generated in the
// loop, each an array of length 1000
// with values (draw % 1601 - 800) * 50,
// so in -40000..40000 in steps of 50,
// from the LCG seeded 3727 (state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536),
// continuing across cases. Each case
// sorts its 1000 squares and splits
// them at the middle; generation is
// inside the timed region for every
// implementation. The sink folds each
// answer with fold(check, ans) =
// ((check * 131 + ans) % 1000000007 +
// 1000000007) % 1000000007 and prints
// "1000 cases: checksum N".
//
fn max_alternating_sum(nums: &[i64]) -> i64 {
    let mut sq: Vec<i64> = nums
        .iter()
        .map(|x| x * x)
        .collect();
    sq.sort_unstable();
    let mut ans: i64 = 0;
    for i in 0..sq.len() {
        if i < sq.len() / 2 {
            ans -= sq[i];
        } else {
            ans += sq[i];
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3727;
    let mut check: i64 = 0;
    for _case in 0..1000 {
        let mut nums: Vec<i64> = Vec::new();
        for _t in 0..1000 {
            nums.push(
                (next_random(&mut seed) % 1601
                    - 800) * 50);
        }
        check = ((check * 131
            + max_alternating_sum(&nums))
            % 1000000007 + 1000000007)
            % 1000000007;
    }
    println!("1000 cases: checksum {}",
        check);
}
