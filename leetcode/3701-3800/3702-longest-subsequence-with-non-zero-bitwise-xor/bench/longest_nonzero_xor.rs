// Bench for LeetCode #3702: the star arm on
// 20000 cases generated in the loop. The LCG
// seeded 3702 -- state = (state * 1103515245
// + 12345) % 2147483648, draw = state / 65536
// -- continues across cases, and each case
// builds an array of length 1000 with values
// draw * 30000 (below the 10^9 ceiling, since
// draw < 32768). Each case runs the star arm:
// fold the array to its total XOR, test for
// any non-zero element, answer 1000, 999 or
// 0; generation is inside the timed region
// for every implementation. The sink folds
// each answer with fold(check, ans), where
// fold(check, v) = (check * 131 + v) %
// 1000000007, and prints "20000 cases:
// checksum N".
//

fn longest_subsequence(nums: &[i64]) -> i64 {
    let total = nums.iter()
        .fold(0i64, |acc, x| acc ^ *x);
    let any_nonzero = nums.iter()
        .any(|x| *x != 0);
    if total != 0 {
        return nums.len() as i64;
    }
    if any_nonzero {
        return nums.len() as i64 - 1;
    }
    0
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
    let mut state: i64 = 3702;
    let mut check: i64 = 0;
    for _case in 0..20000 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..1000 {
            nums.push(
                next_random(&mut state) * 30000);
        }
        check = fold(check,
            longest_subsequence(&nums));
    }
    println!("20000 cases: checksum {}", check);
}
