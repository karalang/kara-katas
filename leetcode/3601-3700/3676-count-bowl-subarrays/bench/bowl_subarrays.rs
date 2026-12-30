// Bench for LeetCode #3676: the star arm on 100
// cases generated in the loop. Each case is
// 100000 elements -- the length ceiling -- a
// distinct permutation built from the LCG seeded
// 3676, state = (state * 1103515245 + 12345) %
// 2147483648, one step per case giving an offset
// state % 100000, element i equal to (((i * 7919
// + offset) % 100000) + 1) * 10000: 7919 is
// coprime to 100000, so the residues are a
// permutation of 0..99999 and the values span
// 10000..1000000000, touching the value ceiling.
// Each case runs the full star arm, the
// decreasing-stack pass. Generation is inside
// the timed region for every implementation. The
// sink folds every answer as check = (check *
// 131 + ans) % 1000000007 and prints "100 cases:
// checksum N".
//

fn bowl_subarrays(nums: &[i64]) -> i64 {
    let mut stack: Vec<i64> = Vec::new();
    let mut ans: i64 = 0;
    for &x in nums {
        while let Some(&top) = stack.last() {
            if top >= x {
                break;
            }
            stack.pop();
            if !stack.is_empty() {
                ans += 1;
            }
        }
        stack.push(x);
    }
    ans
}

fn main() {
    let mut state: i64 = 3676;
    let mut check: i64 = 0;
    for _case in 0..100 {
        state = (state * 1103515245
            + 12345) % 2147483648;
        let offset = state % 100000;
        let mut nums: Vec<i64> = Vec::new();
        for i in 0..100000 {
            nums.push(((i * 7919 + offset)
                % 100000 + 1) * 10000);
        }
        let ans = bowl_subarrays(&nums);
        check = (check * 131 + ans)
            % 1000000007;
    }
    println!("100 cases: checksum {}", check);
}
