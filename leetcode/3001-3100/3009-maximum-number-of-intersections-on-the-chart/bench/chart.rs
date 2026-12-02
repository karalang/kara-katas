// LeetCode #3009: Maximum Number of Intersections on the Chart -- the
// bench twin of chart.kara: heights doubled, each segment a half-open
// coverage opening at +1 and closing at -1, the events sorted and swept.

fn max_intersection_count(y: &[i64]) -> i64 {
    let n = y.len();
    let mut events: Vec<(i64, i64)> = Vec::new();
    for i in 0..n - 1 {
        let (a, b) = (2 * y[i], 2 * y[i + 1]);
        let last = if i == n - 2 { 1 } else { 0 };
        if a < b {
            events.push((a, 1));
            events.push((b + last, -1));
        } else {
            events.push((b + 1 - last, 1));
            events.push((a + 1, -1));
        }
    }
    events.sort();
    let mut running = 0;
    let mut best = 0;
    for &(_, step) in &events {
        running += step;
        best = best.max(running);
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n, rounds) = (20i64, 100000usize, 3i64);
    let mut seed = 3009;
    let mut charts: Vec<Vec<i64>> = Vec::new();
    for c in 0..count {
        let top = [10i64, 1000, 1000000000][(c % 3) as usize];
        let mut y: Vec<i64> = Vec::new();
        while y.len() < n {
            let hi = next_random(&mut seed);
            let lo = next_random(&mut seed);
            let h = 1 + (hi * 65536 + lo) % top;
            if y.is_empty() || y[y.len() - 1] != h {
                y.push(h);
            }
        }
        charts.push(y);
    }
    let mut check = 0;
    for round in 0..rounds {
        for y in &charts {
            check = (check * 31 + max_intersection_count(y) + round) % 1000000007;
        }
    }
    println!("{} charts of {} points, {} rounds: checksum {}", count, n, rounds, check);
}
