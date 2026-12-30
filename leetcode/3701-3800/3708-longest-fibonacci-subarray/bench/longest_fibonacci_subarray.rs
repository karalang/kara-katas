// Bench for LeetCode #3708: the star arm
// on 20000 cases generated in the loop.
// The LCG seeded 3708 -- state = (state
// * 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continues
// across cases, and each case builds an
// array of length 500 planting Fibonacci
// extensions: at each position i >= 2,
// if draw % 3 == 0 and the sum of the
// previous two is at most 10^9, that sum
// is pushed, otherwise a fresh value
// 1 + (draw / 3) % 6 in 1..6 is pushed,
// so values stay within the constraints
// and answers run from 5 to 16. Each
// case runs the star arm: one scan
// keeping the current run length,
// extending on a matching triple and
// resetting to 2 otherwise; generation
// is inside the timed region for every
// implementation. The sink folds each
// answer with fold(check, ans), where
// fold(check, v) = (check * 131 + v) %
// 1000000007, and prints "20000 cases:
// checksum N".
//

fn longest_fibonacci_subarray(
        nums: &[i64]) -> i64 {
    if nums.len() < 2 {
        return nums.len() as i64;
    }
    let mut cur: i64 = 2;
    let mut best: i64 = 2;
    for i in 2..nums.len() {
        if nums[i] == nums[i - 1]
                + nums[i - 2] {
            cur += 1;
        } else {
            cur = 2;
        }
        if cur > best {
            best = cur;
        }
    }
    best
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
    let mut state: i64 = 3708;
    let mut check: i64 = 0;
    for _case in 0..20000 {
        let mut nums: Vec<i64> = Vec::new();
        for i in 0..500usize {
            let draw = next_random(&mut state);
            if i >= 2 && draw % 3 == 0
                    && nums[i - 1] + nums[i - 2]
                        <= 1000000000 {
                nums.push(nums[i - 1]
                    + nums[i - 2]);
            } else {
                nums.push(1 + (draw / 3) % 6);
            }
        }
        check = fold(check,
            longest_fibonacci_subarray(&nums));
    }
    println!("20000 cases: checksum {}", check);
}
