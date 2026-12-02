// LeetCode #3111 bench -- the ★ arm: x sorted, the leftmost point not
// yet covered starts a rectangle reaching x + w.

fn min_rectangles_to_cover_points(points: &[Vec<i64>], w: i64) -> i64 {
    let mut xs: Vec<i64> = points.iter().map(|p| p[0]).collect();
    xs.sort();
    let mut count = 0;
    let mut reach = -1;
    for &x in &xs {
        if x > reach {
            count += 1;
            reach = x + w;
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n) = (12, 200000);
    let mut seed = 3111;
    let mut cases: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..count {
        let points: Vec<Vec<i64>> = (0..n)
            .map(|_| {
                let high = next_random(&mut seed);
                let low = next_random(&mut seed);
                vec![(high * 32768 + low) % 1000000001, next_random(&mut seed)]
            })
            .collect();
        cases.push(points);
    }
    let mut check = 0;
    for (r, points) in cases.iter().enumerate() {
        // w = 0, every distinct x its own rectangle, and w = 5000 (r + 1)
        for w in [0, 5000 * (r as i64 + 1)] {
            check = (check * 31 + min_rectangles_to_cover_points(points, w)) % 1000000007;
        }
    }
    println!("{} sets of {} points, 2 widths each: checksum {}", count, n, check);
}
