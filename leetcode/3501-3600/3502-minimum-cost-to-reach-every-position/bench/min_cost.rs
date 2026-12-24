// LeetCode #3502 bench -- Rust: the star arm
// (iter().scan(i64::MAX, ...).collect(), the
// running minimum as scan state) on 20000 random
// cost arrays of length 100 (the constraint
// maximum) with values in 1..=100 from the LCG
// (seed 3502). Generation is inside the timed
// region. The checksum folds in every answer
// element.

fn min_cost(cost: &[i64]) -> Vec<i64> {
    cost.iter()
        .scan(i64::MAX, |best, &c| {
            *best = (*best).min(c);
            Some(*best)
        })
        .collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3502;
    let mut check: i64 = 0;
    for _case in 0..20000 {
        let cost: Vec<i64> = (0..100)
            .map(|_| 1 + next_random(&mut seed) % 100)
            .collect();
        for x in min_cost(&cost).iter() {
            check = (check * 131 + *x) % 1000000007;
        }
    }
    println!("20000 random cases: checksum {}", check);
}
