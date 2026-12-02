// LeetCode #2943: Maximize Area of Square Hole in Grid -- Rust mirror of
// hole.kara (★): each bar list cloned and sorted, the longest run found
// in one scan, the side the shorter run plus one.

fn longest_gap(bars: &[i64]) -> i64 {
    let mut sorted = bars.to_vec();
    sorted.sort();
    let mut best = 1;
    let mut run = 1;
    for i in 1..sorted.len() {
        if sorted[i] == sorted[i - 1] + 1 {
            run += 1;
        } else {
            run = 1;
        }
        best = best.max(run);
    }
    best + 1
}

fn maximize_square_hole_area(_n: i64, _m: i64, h_bars: &[i64], v_bars: &[i64]) -> i64 {
    let side = longest_gap(h_bars).min(longest_gap(v_bars));
    side * side
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_bars(seed: &mut i64) -> Vec<i64> {
    let mut bars = Vec::new();
    let mut x = 2;
    while bars.len() < 100 {
        bars.push(x);
        x += 1 + next_random(seed) % 2;
    }
    for i in (1..bars.len()).rev() {
        let j = (next_random(seed) % (i as i64 + 1)) as usize;
        bars.swap(i, j);
    }
    bars
}

fn main() {
    let count = 20000;
    let rounds = 20;
    let n = 1000000000;
    let mut seed = 2943;
    let mut cases = Vec::new();
    for _ in 0..count {
        let h = random_bars(&mut seed);
        let v = random_bars(&mut seed);
        cases.push((h, v));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (h, v) in cases.iter() {
            check = (check * 31 + maximize_square_hole_area(n, n, h, v) + round) % 1000000007;
        }
    }
    println!("{count} grids of 100 bars each way, {rounds} rounds: checksum {check}");
}
