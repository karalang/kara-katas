// LeetCode #3102 bench -- the ★ arm's mirror: turned 45 degrees, only the
// four extremes of x + y and x - y are worth removing; each such
// removal's spreads measured again over the rest.

fn spread_without(points: &[Vec<i64>], skip: usize) -> i64 {
    let mut sum_low = i64::MAX;
    let mut sum_high = i64::MIN;
    let mut diff_low = i64::MAX;
    let mut diff_high = i64::MIN;
    for (i, p) in points.iter().enumerate() {
        if i == skip {
            continue;
        }
        sum_low = sum_low.min(p[0] + p[1]);
        sum_high = sum_high.max(p[0] + p[1]);
        diff_low = diff_low.min(p[0] - p[1]);
        diff_high = diff_high.max(p[0] - p[1]);
    }
    (sum_high - sum_low).max(diff_high - diff_low)
}

fn minimum_distance(points: &[Vec<i64>]) -> i64 {
    let n = points.len();
    let sum = |i: &usize| points[*i][0] + points[*i][1];
    let diff = |i: &usize| points[*i][0] - points[*i][1];
    let candidates = [
        (0..n).min_by_key(sum).unwrap(),
        (0..n).max_by_key(sum).unwrap(),
        (0..n).min_by_key(diff).unwrap(),
        (0..n).max_by_key(diff).unwrap(),
    ];
    candidates.iter().map(|&c| spread_without(points, c)).min().unwrap()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn coordinate(seed: &mut i64, limit: i64) -> i64 {
    let high = next_random(seed);
    let low = next_random(seed);
    1 + (high * 32768 + low) % limit
}

fn main() {
    let (count, size) = (20, 100000);
    let mut seed = 3102;
    let mut cases: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..count {
        let mut points: Vec<Vec<i64>> = Vec::with_capacity(size);
        for _ in 0..size {
            let x = coordinate(&mut seed, 100000000);
            let y = coordinate(&mut seed, 100000000);
            points.push(vec![x, y]);
        }
        cases.push(points);
    }
    let mut check = 0;
    for points in cases.iter() {
        check = (check * 31 + minimum_distance(points)) % 1000000007;
    }
    println!("{} sets of {} points: checksum {}", count, size, check);
}
