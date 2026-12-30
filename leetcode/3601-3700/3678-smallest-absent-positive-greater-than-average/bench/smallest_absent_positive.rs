// Bench for LeetCode #3678: the star arm on
// 20000 cases generated in the loop. Each case
// is 100 elements -- the length ceiling -- with
// values in -100..100, the full value range,
// drawn one per element from the LCG seeded
// 3678, state = (state * 1103515245 + 12345) %
// 2147483648, value = -100 + (state / 65536) %
// 201. Each case runs the full star arm: the
// Set build, the sum, and the membership scan
// from max(1, floor(avg) + 1). Generation is
// inside the timed region for every
// implementation. The sink folds every answer
// as check = (check * 131 + ans) % 1000000007
// and prints "20000 cases: checksum N".
//


use std::collections::HashSet;

fn smallest_absent_positive(nums: &[i64]) -> i64 {
    let mut seen: HashSet<i64> = HashSet::new();
    let mut sum: i64 = 0;
    for &x in nums {
        seen.insert(x);
        sum += x;
    }
    let mut candidate = 1.max(
        sum.div_euclid(nums.len() as i64) + 1);
    while seen.contains(&candidate) {
        candidate += 1;
    }
    candidate
}

fn main() {
    let mut state: i64 = 3678;
    let mut check: i64 = 0;
    for _case in 0..20000 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..100 {
            state = (state * 1103515245
                + 12345) % 2147483648;
            nums.push(-100 + (state / 65536) % 201);
        }
        let ans = smallest_absent_positive(&nums);
        check = (check * 131 + ans)
            % 1000000007;
    }
    println!("20000 cases: checksum {}", check);
}
