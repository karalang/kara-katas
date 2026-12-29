// Bench for LeetCode #3625: the
// star arm on 20 queries, each
// the 25x20 grid of 500 points
// (the constraint ceiling),
// point (j, i) for j in 0..25
// and i in 0..20, regenerated
// inside the loop. Generation
// is inside the timed region for
// every implementation. Each
// query answers 63639398. The
// sink folds every answer as
// check = (check * 131 + got) %
// 1000000007 and prints "20
// cases: checksum N".

use std::collections::HashMap;

fn gcd_abs(a: i64, b: i64) -> i64 {
    let mut x = a.abs();
    let mut y = b.abs();
    while y != 0 {
        let r = x % y;
        x = y;
        y = r;
    }
    x
}

fn choose2(c: i64) -> i64 {
    c * (c - 1) / 2
}

fn trapezoids_ii(points: &[Vec<i64>]) -> i64 {
    for p in points {
        if p.len() != 2 {
            return 0;
        }
    }
    let mut by_dir: HashMap<i64, i64> =
        HashMap::new();
    let mut by_line: HashMap<i64, i64> =
        HashMap::new();
    let mut by_mid: HashMap<i64, i64> =
        HashMap::new();
    let mut by_mid_dir: HashMap<i64, i64> =
        HashMap::new();
    let n = points.len();
    for i in 0..n {
        for j in i + 1..n {
            let x1 = points[i][0];
            let y1 = points[i][1];
            let x2 = points[j][0];
            let y2 = points[j][1];
            let mut dx = x2 - x1;
            let mut dy = y2 - y1;
            if dx == 0 && dy == 0 {
                return 0;
            }
            let g = gcd_abs(dx, dy);
            dx /= g;
            dy /= g;
            if dx < 0 || (dx == 0 && dy < 0) {
                dx = -dx;
                dy = -dy;
            }
            let c = dy * x1 - dx * y1;
            let dir_key = (dx + 2000) * 4001
                + (dy + 2000);
            let line_key = dir_key * 8000001
                + (c + 4000000);
            let mid_key = (x1 + x2 + 2000)
                * 4001 + (y1 + y2 + 2000);
            let mid_dir_key = mid_key
                * 16008001 + dir_key;
            *by_dir.entry(dir_key)
                .or_insert(0) += 1;
            *by_line.entry(line_key)
                .or_insert(0) += 1;
            *by_mid.entry(mid_key)
                .or_insert(0) += 1;
            *by_mid_dir.entry(mid_dir_key)
                .or_insert(0) += 1;
        }
    }
    let mut ans: i64 = 0;
    for c in by_dir.values() {
        ans += choose2(*c);
    }
    for c in by_line.values() {
        ans -= choose2(*c);
    }
    for c in by_mid.values() {
        ans -= choose2(*c);
    }
    for c in by_mid_dir.values() {
        ans += choose2(*c);
    }
    ans
}

fn main() {
    let mut check: i64 = 0;
    for _q in 0..20 {
        let mut points: Vec<Vec<i64>> =
            Vec::with_capacity(500);
        for i in 0..20 {
            for j in 0..25 {
                points.push(vec![j, i]);
            }
        }
        check = (check * 131
            + trapezoids_ii(&points))
            % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
