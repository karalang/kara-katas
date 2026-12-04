// LeetCode #3380 -- the bench in Rust, the ★ arm: a rectangle is fixed by
// its lower-left and upper-right corners; for each such pair of points,
// the other two corners must be points too, found in a `HashSet`, and no
// other point may lie inside the rectangle or on its edges. The largest
// area kept in an `Option`.
use std::collections::HashSet;

fn max_rectangle_area(points: &Vec<Vec<i64>>) -> i64 {
    let at: HashSet<(i64, i64)> = points.iter().map(|p| (p[0], p[1])).collect();
    let mut best: Option<i64> = None;
    for a in points.iter() {
        for b in points.iter() {
            let (x1, y1, x2, y2) = (a[0], a[1], b[0], b[1]);
            if x1 >= x2 || y1 >= y2 {
                continue;
            }
            if !at.contains(&(x1, y2)) || !at.contains(&(x2, y1)) {
                continue;
            }
            let within = points.iter().filter(|p| p[0] >= x1 && p[0] <= x2 && p[1] >= y1 && p[1] <= y2).count();
            if within == 4 {
                let area = (x2 - x1) * (y2 - y1);
                best = Some(best.map_or(area, |b| b.max(area)));
            }
        }
    }
    best.unwrap_or(-1)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

// a point from 0 to top in each coordinate, not yet among the points
fn fresh(seed: &mut i64, points: &Vec<Vec<i64>>, top: i64) -> Vec<i64> {
    loop {
        let p = vec![next_random(seed) % (top + 1), next_random(seed) % (top + 1)];
        if !points.contains(&p) {
            return p;
        }
    }
}

fn main() {
    // 10 points, the constraints' most, on a grid from 0 to 4 so that
    // rectangles are common, drawn once; then 300000 rounds, the r-th moving
    // one point to a place no point holds and answering again
    let mut seed: i64 = 3380;
    let mut points: Vec<Vec<i64>> = Vec::new();
    while points.len() < 10 {
        let p = fresh(&mut seed, &points, 4);
        points.push(p);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..300000usize {
        points[r % 10] = fresh(&mut seed, &points, 4);
        let got = max_rectangle_area(&points);
        total += got;
        check = (check * 31 + got + 1) % 1000000007;
    }
    println!("300000 rounds over 10 points: sum {}, checksum {}", total, check);
}
