// LeetCode #2998: Minimum Number of Operations to Make X and Y Equal --
// the bench twin of steps.kara: above y, the walk down against the four
// ways to a multiple of 5 or 11 and a division, memoized in a HashMap.
use std::collections::HashMap;

fn fewest(x: i64, y: i64, memo: &mut HashMap<i64, i64>) -> i64 {
    if x <= y {
        return y - x;
    }
    if let Some(&known) = memo.get(&x) {
        return known;
    }
    let mut best = x - y;
    for d in [5, 11] {
        let down = x % d;
        best = best.min(down + 1 + fewest(x / d, y, memo));
        best = best.min(d - down + 1 + fewest(x / d + 1, y, memo));
    }
    memo.insert(x, best);
    best
}

fn minimum_operations_to_make_equal(x: i64, y: i64) -> i64 {
    let mut memo = HashMap::new();
    fewest(x, y, &mut memo)
}

static mut SEED: i64 = 2998;

fn next_random() -> i64 {
    unsafe {
        SEED = (SEED * 1103515245 + 12345) % 2147483648;
        SEED / 65536
    }
}

fn main() {
    let (count, rounds) = (1000000, 20i64);
    let mut cases: Vec<(i64, i64)> = Vec::new();
    for _ in 0..count {
        let x = 1 + next_random() % 10000;
        let y = 1 + next_random() % 10000;
        cases.push((x, y));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for &(x, y) in &cases {
            check = (check * 31 + minimum_operations_to_make_equal(x, y) + round) % 1000000007;
        }
    }
    println!("{} pairs up to 10000, {} rounds: checksum {}", count, rounds, check);
}
