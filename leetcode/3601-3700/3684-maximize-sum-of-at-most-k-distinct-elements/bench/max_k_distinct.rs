// Bench for LeetCode #3684: the star arm on
// 20000 cases generated in the loop. The LCG
// seeded 3684 -- state = (state * 1103515245 +
// 12345) % 2147483648 -- continues across
// cases, and each case is 100 elements (the
// constraint ceiling), each element state % 100
// + 1 after one LCG step, so values span 1..100
// and duplicates are frequent. Each case takes
// its 25 largest distinct values in descending
// order -- sort, dedup, reverse, take 25 -- and
// every output element x folds into the sink as
// check = (check * 131 + x) % 1000000007.
// Generation is inside the timed region for
// every implementation. Prints "20000 cases:
// checksum N".
//

fn main() {
    let mut state: i64 = 3684;
    let mut check: i64 = 0;
    for _case in 0..20000 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..100 {
            state = (state * 1103515245
                + 12345) % 2147483648;
            nums.push(state % 100 + 1);
        }
        nums.sort();
        nums.dedup();
        nums.reverse();
        nums.truncate(25);
        for x in nums.iter() {
            check = (check * 131 + *x)
                % 1000000007;
        }
    }
    println!("20000 cases: checksum {}", check);
}
