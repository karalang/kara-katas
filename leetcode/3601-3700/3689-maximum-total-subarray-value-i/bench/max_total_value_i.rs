// Bench for LeetCode #3689: the star arm on
// 500 cases generated in the loop. The LCG
// seeded 3689 -- state = (state * 1103515245 +
// 12345) % 2147483648 -- continues across
// cases, and each case is 5000 elements, each
// element state % 1000000001 after one LCG
// step, so values span 0..1000000000; one
// further LCG step gives k = 1 + state %
// 100000, spanning 1..100000. Each case
// answers k * (max - min) and the answer x
// folds into the sink as check = (check * 131 +
// x) % 1000000007. Generation is inside the
// timed region for every implementation. Prints
// "500 cases: checksum N".
//

fn main() {
    let mut state: i64 = 3689;
    let mut check: i64 = 0;
    for _case in 0..500 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..5000 {
            state = (state * 1103515245
                + 12345) % 2147483648;
            nums.push(state % 1000000001);
        }
        state = (state * 1103515245
            + 12345) % 2147483648;
        let k = 1 + state % 100000;
        let ans = k
            * (nums.iter().cloned().max()
                    .unwrap_or(0)
                - nums.iter().cloned().min()
                    .unwrap_or(0));
        check = (check * 131 + ans)
            % 1000000007;
    }
    println!("500 cases: checksum {}", check);
}
