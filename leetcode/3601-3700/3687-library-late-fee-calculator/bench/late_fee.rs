// Bench for LeetCode #3687: the star arm on
// 20000 cases generated in the loop. The LCG
// seeded 3687 -- state = (state * 1103515245 +
// 12345) % 2147483648 -- continues across
// cases, and each case is 100 elements, each
// element state % 30 + 1 after one LCG step, so
// values span 1..30 and every fee tier is hit
// often. Each case's total late fee -- 1 for a
// 1-day book, 2 per day for 2..5 days, 3 per
// day above 5 -- folds into the sink as check =
// (check * 131 + total) % 1000000007.
// Generation is inside the timed region for
// every implementation. Prints "20000 cases:
// checksum N".
//

fn main() {
    let mut state: i64 = 3687;
    let mut check: i64 = 0;
    for _case in 0..20000 {
        let mut days: Vec<i64> = Vec::new();
        for _i in 0..100 {
            state = (state * 1103515245
                + 12345) % 2147483648;
            days.push(state % 30 + 1);
        }
        let total: i64 = days
            .iter()
            .map(|d| {
                if *d == 1 {
                    1
                } else if *d >= 2 && *d <= 5 {
                    2 * *d
                } else if *d > 5 {
                    3 * *d
                } else {
                    0
                }
            })
            .sum();
        check = (check * 131 + total)
            % 1000000007;
    }
    println!("20000 cases: checksum {}", check);
}
