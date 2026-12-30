// Bench for LeetCode #3681: the star arm on
// 20 cases generated in the loop. Each case
// is 100000 elements -- the length ceiling
// -- drawn by the LCG seeded 3681, state =
// (state * 1103515245 + 12345) % 2147483648,
// continuing across cases, one step per
// element giving value ((state / 65536) *
// 1103515245) % 1000000001, so values span
// the full range up to the 10^9 ceiling.
// Each case runs the full star arm, the
// leading-bit basis insertion and the
// descending greedy pass; with 100000
// full-range values the basis saturates at
// full rank and every case answers
// 1073741823 = 2^30 - 1, so the timed work
// is the insertion throughput at the
// ceiling. Generation is inside the timed
// region for every implementation. The sink
// folds every answer as check = (check *
// 131 + ans) % 1000000007 and prints "20
// cases: checksum N".

fn max_xor_subsequences(nums: &[i64]) -> i64 {
    let mut basis = [0i64; 31];
    for &v in nums {
        let mut x = v;
        while x > 0 {
            let b = (63 - x.leading_zeros())
                as usize;
            if basis[b] == 0 {
                basis[b] = x;
                break;
            }
            x ^= basis[b];
        }
    }
    let mut ans: i64 = 0;
    for b in (0..31).rev() {
        ans = ans.max(ans ^ basis[b]);
    }
    ans
}

fn main() {
    let mut state: i64 = 3681;
    let mut check: i64 = 0;
    for _case in 0..20 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..100000 {
            state = (state * 1103515245
                + 12345) % 2147483648;
            nums.push(((state / 65536)
                * 1103515245) % 1000000001);
        }
        let ans = max_xor_subsequences(&nums);
        check = (check * 131 + ans)
            % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
