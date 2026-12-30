// Bench for LeetCode #3679: the star arm on
// 20 cases generated in the loop. Each case
// is 100000 arrivals -- the length ceiling --
// drawn from about 100 types by the LCG
// seeded 3679, state = (state * 1103515245 +
// 12345) % 2147483648, continuing across
// cases, one step per arrival giving type 1 +
// (state / 65536) % 100, with w = 1000 and m
// = 5: a type expects about 10 arrivals per
// window against a cap of 5 kept, so over
// half of all arrivals are discarded and both
// the keep and discard paths run hot. Each
// case runs the full star arm, the sliding-
// window Map counts with kept flags.
// Generation is inside the timed region for
// every implementation. The sink folds every
// answer as check = (check * 131 + ans) %
// 1000000007 and prints "20 cases: checksum
// N".

use std::collections::HashMap;

fn min_arrivals_to_discard(
    arrivals: &[i64],
    w: i64,
    m: i64,
) -> i64 {
    let mut counts: HashMap<i64, i64> =
        HashMap::new();
    let mut kept = vec![false; arrivals.len()];
    let mut discards: i64 = 0;
    for i in 0..arrivals.len() {
        if i as i64 >= w && kept[i - w as usize] {
            let old = arrivals[i - w as usize];
            *counts.entry(old).or_insert(0) -= 1;
        }
        let c = *counts
            .get(&arrivals[i])
            .unwrap_or(&0);
        if c < m {
            kept[i] = true;
            counts.insert(arrivals[i], c + 1);
        } else {
            discards += 1;
        }
    }
    discards
}

fn main() {
    let mut state: i64 = 3679;
    let mut check: i64 = 0;
    for _case in 0..20 {
        let mut arrivals: Vec<i64> = Vec::new();
        for _i in 0..100000 {
            state = (state * 1103515245
                + 12345) % 2147483648;
            arrivals.push(
                1 + (state / 65536) % 100);
        }
        let ans = min_arrivals_to_discard(
            &arrivals, 1000, 5);
        check = (check * 131 + ans)
            % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
