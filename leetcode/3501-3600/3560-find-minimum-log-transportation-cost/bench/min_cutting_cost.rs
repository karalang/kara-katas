// LeetCode #3560 bench -- Rust: the
// star arm (the closed form
// k * (x - k) on the longer log x when
// x > k, else 0) on 5000000 valid
// triples generated in the loop from
// the LCG (seed 3560): k uniform in
// 2..100000, then one mode in three --
// both logs at most k, the first log
// in k + 1..2k with the second at most
// k, or the mirror image -- so every
// triple is transportable. Generation
// is inside the timed region; the star
// arm itself is O(1), so the loop is
// mostly LCG and checksum work. The
// checksum folds in every answer as
// check = (check * 131 + got %
// 1000000007 + 1) % 1000000007.

fn min_cutting_cost(n: i64, m: i64, k: i64)
        -> i64 {
    let x = n.max(m);
    if x <= k {
        0
    } else {
        k * (x - k)
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3560;
    let mut check: i64 = 0;
    for _case in 0..5000000 {
        let k = 2
            + next_random(&mut seed) % 99999;
        let mode = next_random(&mut seed) % 3;
        let (n, m) = if mode == 0 {
            (1 + next_random(&mut seed) % k,
             1 + next_random(&mut seed) % k)
        } else if mode == 1 {
            (k + 1 + next_random(&mut seed) % k,
             1 + next_random(&mut seed) % k)
        } else {
            (1 + next_random(&mut seed) % k,
             k + 1 + next_random(&mut seed) % k)
        };
        let got = min_cutting_cost(n, m, k);
        check = (check * 131
            + got % 1000000007 + 1)
            % 1000000007;
    }
    println!("5000000 cases: checksum {}", check);
}
