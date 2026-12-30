// Bench for LeetCode #3674: the star arm on
// 20000 cases generated in the loop. Each case
// is 100 elements -- the length ceiling. The LCG
// seeded 3674 (state = (state * 1103515245 +
// 12345) % 2147483648) steps once per case and
// continues across cases. When (state / 65536)
// % 4 == 0 every element is the base value
// 1 + state % 100000, so the case already has
// all elements equal; otherwise element i is
// 1 + (state + 37 * i) % 100000, 100 distinct
// values in 1..100000, so the case needs the one
// operation -- 4915 of the 20000 cases are of the
// all-equal kind. Each case runs the full star
// arm: the smallest and largest elements are
// scanned for and compared. Generation is inside
// the timed region for every implementation. The
// sink folds every answer as check = (check *
// 131 + ans) % 1000000007 and prints "20000
// cases: checksum N".
//

fn min_operations(nums: &[i64]) -> i64 {
    if nums.is_empty() {
        return 0;
    }
    let lo = *nums.iter().min().unwrap();
    let hi = *nums.iter().max().unwrap();
    if lo == hi {
        0
    } else {
        1
    }
}

fn main() {
    let mut state: i64 = 3674;
    let mut check: i64 = 0;
    for _case in 0..20000 {
        state = (state * 1103515245
            + 12345) % 2147483648;
        let base = 1 + state % 100000;
        let equal = (state / 65536) % 4 == 0;
        let mut nums: Vec<i64> = Vec::new();
        for i in 0..100 {
            if equal {
                nums.push(base);
            } else {
                nums.push(1 + (state + 37 * i)
                    % 100000);
            }
        }
        let ans = min_operations(&nums);
        check = (check * 131 + ans)
            % 1000000007;
    }
    println!("20000 cases: checksum {}", check);
}
