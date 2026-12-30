// Bench for LeetCode #3683: the star arm on
// 20000 cases generated in the loop. Each case
// is 100 tasks -- the length ceiling -- with
// start and duration each in 1..100, the full
// value range, drawn two per task from the LCG
// seeded 3683, state = (state * 1103515245 +
// 12345) % 2147483648, value = 1 + (state /
// 65536) % 100. Each case runs the full star
// arm: map every task to its finish s + t and
// take the minimum. Generation is inside the
// timed region for every implementation. The
// sink folds every answer as check = (check *
// 131 + ans) % 1000000007 and prints "20000
// cases: checksum N".
//


fn earliest_time(tasks: &[Vec<i64>]) -> i64 {
    tasks.iter().map(|t| t[0] + t[1]).min().unwrap()
}

fn main() {
    let mut state: i64 = 3683;
    let mut check: i64 = 0;
    for _case in 0..20000 {
        let mut tasks: Vec<Vec<i64>> = Vec::new();
        for _i in 0..100 {
            state = (state * 1103515245
                + 12345) % 2147483648;
            let s = 1 + (state / 65536) % 100;
            state = (state * 1103515245
                + 12345) % 2147483648;
            let t = 1 + (state / 65536) % 100;
            tasks.push(vec![s, t]);
        }
        let ans = earliest_time(&tasks);
        check = (check * 131 + ans)
            % 1000000007;
    }
    println!("20000 cases: checksum {}", check);
}
