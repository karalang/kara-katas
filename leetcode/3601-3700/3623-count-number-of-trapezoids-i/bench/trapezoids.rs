// Bench for LeetCode #3623: the
// star arm on 20 queries, each
// 100000 points (the constraint
// ceiling) generated in the loop
// from the LCG seeded 3623 --
// state = (state * 1103515245 +
// 12345) % 2147483648, draw =
// state / 65536 -- continuing
// across queries. Point i is
// [i - 50000, draw % 4096 -
// 2048], one draw per point, so
// x keeps points distinct and
// about 24 points share each of
// the 4096 y levels. Generation
// is inside the timed region for
// every implementation. The sink
// folds every answer as check =
// (check * 131 + got) %
// 1000000007 and prints "20
// cases: checksum N".

use std::collections::HashMap;

fn trapezoids(points: &[Vec<i64>]) -> i64 {
    let mut counts: HashMap<i64, i64> =
        HashMap::new();
    for p in points {
        if p.len() != 2 {
            return 0;
        }
        *counts.entry(p[1]).or_insert(0) += 1;
    }
    let mut ans: i64 = 0;
    let mut prev: i64 = 0;
    for c in counts.values() {
        let pairs = (c * (c - 1) / 2) % 1000000007;
        ans = (ans + pairs * prev) % 1000000007;
        prev = (prev + pairs) % 1000000007;
    }
    ans
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3623;
    let mut check: i64 = 0;
    for _q in 0..20 {
        let mut points: Vec<Vec<i64>> =
            Vec::with_capacity(100000);
        for i in 0..100000 {
            let r = next_random(&mut state);
            points.push(vec![i - 50000,
                r % 4096 - 2048]);
        }
        check = (check * 131
            + trapezoids(&points)) % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
