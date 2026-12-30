// Bench for LeetCode #3686: the star arm on
// 200 cases generated in the loop. The LCG
// seeded 3686 -- state = (state * 1103515245 +
// 12345) % 2147483648 -- continues across
// cases, and each case is 5000 elements, each
// element state % 100000 + 1 after one LCG
// step, so values span the full 1..100000
// constraint range with both parities common.
// Each case counts its stable subsequences by
// the four-state DP over last parity and
// trailing run length, and every answer x
// folds into the sink as check = (check * 131
// + x) % 1000000007. Generation is inside the
// timed region for every implementation.
// Prints "200 cases: checksum N".
//

fn stable_subsequences(nums: &[i64]) -> i64 {
    let (mut odd1, mut odd2) = (0i64, 0i64);
    let (mut even1, mut even2) = (0i64, 0i64);
    for x in nums.iter() {
        if x % 2 == 1 {
            let add1 = (1 + even1 + even2)
                % 1000000007;
            let add2 = odd1;
            odd1 = (odd1 + add1) % 1000000007;
            odd2 = (odd2 + add2) % 1000000007;
        } else {
            let add1 = (1 + odd1 + odd2)
                % 1000000007;
            let add2 = even1;
            even1 = (even1 + add1)
                % 1000000007;
            even2 = (even2 + add2)
                % 1000000007;
        }
    }
    (odd1 + odd2 + even1 + even2) % 1000000007
}

fn main() {
    let mut state: i64 = 3686;
    let mut check: i64 = 0;
    for _case in 0..200 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..5000 {
            state = (state * 1103515245
                + 12345) % 2147483648;
            nums.push(state % 100000 + 1);
        }
        check = (check * 131
            + stable_subsequences(&nums))
            % 1000000007;
    }
    println!("200 cases: checksum {}", check);
}
