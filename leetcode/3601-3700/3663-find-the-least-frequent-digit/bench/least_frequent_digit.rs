// Bench for LeetCode #3663: the star
// arm on 300000 cases generated in the
// loop. The LCG seeded 3663 -- state =
// (state * 1103515245 + 12345) %
// 2147483648 -- continues across cases,
// and each case takes n = 1 + state %
// 2147483647, so nearly every case is a
// full ten digits spread over the whole
// constraint range and every digit is
// peeled and counted before the ten
// slots are scanned; no case exits
// early. The work is the per-digit
// peel, the fixed ten-slot frequency
// count and the answer scan, on top of
// the same generation step every
// implementation runs. Generation is
// inside the timed region for every
// implementation. The sink folds every
// answer digit as check = (check * 131
// + answer) % 1000000007 and prints
// "300000 cases: checksum N".

fn least_frequent_digit(n: i64) -> i64 {
    if n == 0 {
        return 0;
    }
    let mut counts: Vec<i64> = vec![0; 10];
    let mut x = if n < 0 { -n } else { n };
    while x > 0 {
        counts[(x % 10) as usize] += 1;
        x /= 10;
    }
    let mut best: i64 = 0;
    let mut best_count: i64 = 11;
    for d in 0..10i64 {
        let c = counts[d as usize];
        if c > 0 && c < best_count {
            best = d;
            best_count = c;
        }
    }
    best
}

fn main() {
    let mut state: i64 = 3663;
    let mut check: i64 = 0;
    for _case in 0..300000 {
        state = (state * 1103515245 + 12345)
            % 2147483648;
        let n = 1 + state % 2147483647;
        let ans = least_frequent_digit(n);
        check = (check * 131 + ans) % 1000000007;
    }
    println!("300000 cases: checksum {}", check);
}
