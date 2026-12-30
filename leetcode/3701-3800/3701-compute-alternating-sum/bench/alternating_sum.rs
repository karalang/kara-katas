// Bench for LeetCode #3701: the star arm on
// 5000 cases generated in the loop. The LCG
// seeded 3701 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536 --
// continues across cases, and each case is
// 1000 values, each draw % 100 + 1, so uniform
// in 1..100; generation is inside the timed
// region for every implementation. Each case
// runs the star arm: enumerate pairs each
// value with its index, map signs it by the
// index's parity, and sum folds the signed
// values. The sink folds each answer with
// fold(check, ans + 100000), where fold(check,
// v) = (check * 131 + v) % 1000000007 -- the
// shift keeps every folded value positive,
// since no answer here is below -50000 -- and
// prints "5000 cases: checksum N".
//

fn alternating_sum(nums: &[i64]) -> i64 {
    nums.iter()
        .enumerate()
        .map(|(i, x)| if i % 2 == 0 { *x } else { -*x })
        .sum()
}

fn fold(check: i64, val: i64) -> i64 {
    (check * 131 + val) % 1000000007
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3701;
    let mut check: i64 = 0;
    for _case in 0..5000 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..1000 {
            nums.push(next_random(&mut state) % 100 + 1);
        }
        check = fold(check,
            alternating_sum(&nums) + 100000);
    }
    println!("5000 cases: checksum {}", check);
}
