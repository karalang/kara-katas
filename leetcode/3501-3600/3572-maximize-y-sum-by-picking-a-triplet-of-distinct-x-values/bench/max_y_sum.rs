// LeetCode #3572 bench -- Rust: the
// star arm (best y per x in a
// HashMap, then the three largest
// per-x bests summed, -1 below three
// distinct x) on 200 cases of length
// 100000 generated in the loop from
// the LCG (seed 3572): each index
// draws x in 1..1000 first, then y
// in 1..1000000, so about 1000
// distinct x values per case and the
// map does the work. Generation is
// inside the timed region. The
// checksum folds in every answer as
// check = (check * 131 + got + 1) %
// 1000000007 (the +1 keeps a -1
// answer's contribution nonnegative).

use std::collections::HashMap;

fn max_y_sum(x: &Vec<i64>, y: &Vec<i64>)
        -> i64 {
    let mut best: HashMap<i64, i64> =
        HashMap::new();
    for i in 0..x.len() {
        let slot = best.entry(x[i]).or_insert(0);
        if y[i] > *slot {
            *slot = y[i];
        }
    }
    let mut vals: Vec<i64> =
        best.values().cloned().collect();
    if vals.len() < 3 {
        return -1;
    }
    vals.sort();
    let m = vals.len();
    vals[m - 1] + vals[m - 2] + vals[m - 3]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3572;
    let mut check: i64 = 0;
    for _case in 0..200 {
        let mut xs: Vec<i64> = Vec::new();
        let mut ys: Vec<i64> = Vec::new();
        for _i in 0..100000 {
            xs.push(1
                + next_random(&mut seed) % 1000);
            ys.push(1
                + next_random(&mut seed)
                    % 1000000);
        }
        let got = max_y_sum(&xs, &ys);
        check = (check * 131 + got + 1)
            % 1000000007;
    }
    println!("200 cases: checksum {}", check);
}
