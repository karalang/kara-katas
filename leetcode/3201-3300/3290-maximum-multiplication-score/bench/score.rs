// LeetCode #3290 -- the bench, in Rust, the same as score.kara: best[j] is
// the largest score with the first j values of a matched to indices of b
// seen so far; each b[i] extends every stage by one, the stages taken
// from the last down so that b[i] is used at most once.

fn max_score(a: &Vec<i64>, b: &Vec<i64>) -> i64 {
    let none = i64::MIN / 2;
    let mut best = [0, none, none, none, none];
    for &x in b.iter() {
        for j in (0..4).rev() {
            best[j + 1] = best[j + 1].max(best[j] + a[j] * x);
        }
    }
    best[4]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn value_of(limit: i64, seed: &mut i64) -> i64 {
    let high = next_random(seed);
    let low = next_random(seed);
    (high * 32768 + low) % (2 * limit + 1) - limit
}

fn main() {
    // 45 cases of b with 100000 values, the constraints' most, and a,
    // everything from -10^5 to 10^5, all drawn before any is answered
    let mut seed = 3290i64;
    let mut cases: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..45 {
        let a: Vec<i64> = (0..4).map(|_| value_of(100000, &mut seed)).collect();
        let b: Vec<i64> = (0..100000).map(|_| value_of(100000, &mut seed)).collect();
        cases.push((a, b));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for (a, b) in cases.iter() {
        let score = max_score(a, b);
        total += score;
        check = (check * 31 + score % 1000000007 + 1000000007) % 1000000007;
    }
    println!("45 cases of 100000 values: score sum {}, checksum {}", total, check);
}
