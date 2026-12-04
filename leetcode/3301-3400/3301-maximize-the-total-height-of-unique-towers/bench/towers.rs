// LeetCode #3301 -- the bench, in Rust, the same as towers.kara: the
// limits sorted from the top, each tower taking its own limit or one less
// than the tower before it, whichever is lower, and -1 once a tower has
// no height left.

fn maximum_total_sum(maximum_height: &[i64]) -> i64 {
    let mut heights = maximum_height.to_vec();
    heights.sort();
    heights.reverse();
    let mut total = 0i64;
    let mut cap = i64::MAX;
    for &h in heights.iter() {
        cap = (cap - 1).min(h);
        if cap <= 0 {
            return -1;
        }
        total += cap;
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 60 arrays of 100000 limits, the constraints' most, from 1 to 10^9,
    // all drawn before any is answered
    let mut seed = 3301i64;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..60 {
        cases.push(
            (0..100000)
                .map(|_| {
                    let high = next_random(&mut seed);
                    1 + (high * 32768 + next_random(&mut seed)) % 1000000000
                })
                .collect(),
        );
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for heights in cases.iter() {
        let best = maximum_total_sum(heights);
        total += best;
        check = (check * 31 + best + 1) % 1000000007;
    }
    println!("60 arrays of 100000 towers: best sum {}, checksum {}", total, check);
}
