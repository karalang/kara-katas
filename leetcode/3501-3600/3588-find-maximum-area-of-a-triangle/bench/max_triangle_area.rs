// Bench for LeetCode #3588: the star arm on 20
// cases of n = 100000 (the constraint
// ceiling), generated in the loop: for case c
// and index i, idx = (i * 7919 + c * 104729) %
// 1000000 and the point is (idx % 1000 + 1,
// idx / 1000 + 1) -- 7919 is coprime to
// 1000000, so the points in a case are unique,
// spread over a 1000-by-1000 grid with about
// 100 points sharing each x and each y, which
// is what makes the grouping maps and the
// span-times-height scoring do real work.
// Generation is inside the timed region for
// every implementation. The sink folds every
// answer as check = (check * 131 + (got + 1) %
// 1000000007) % 1000000007 and prints "20
// cases: checksum N".

use std::collections::HashMap;

fn max_triangle_area(coords: &[Vec<i64>]) -> i64 {
    if coords.len() < 3 {
        return -1;
    }
    let mut by_x: HashMap<i64, (i64, i64)> =
        HashMap::new();
    let mut by_y: HashMap<i64, (i64, i64)> =
        HashMap::new();
    let mut min_x = coords[0][0];
    let mut max_x = coords[0][0];
    let mut min_y = coords[0][1];
    let mut max_y = coords[0][1];
    for p in coords {
        let x = p[0];
        let y = p[1];
        min_x = min_x.min(x);
        max_x = max_x.max(x);
        min_y = min_y.min(y);
        max_y = max_y.max(y);
        let ex = by_x.entry(x).or_insert((y, y));
        if y < ex.0 {
            ex.0 = y;
        }
        if y > ex.1 {
            ex.1 = y;
        }
        let ey = by_y.entry(y).or_insert((x, x));
        if x < ey.0 {
            ey.0 = x;
        }
        if x > ey.1 {
            ey.1 = x;
        }
    }
    let mut best: i64 = 0;
    for (x, span) in by_x.iter() {
        let height = (*x - min_x).max(max_x - *x);
        let cand = (span.1 - span.0) * height;
        if cand > best {
            best = cand;
        }
    }
    for (y, span) in by_y.iter() {
        let height = (*y - min_y).max(max_y - *y);
        let cand = (span.1 - span.0) * height;
        if cand > best {
            best = cand;
        }
    }
    if best == 0 {
        -1
    } else {
        best
    }
}

fn main() {
    let mut check: i64 = 0;
    for c in 0..20i64 {
        let mut coords: Vec<Vec<i64>> = Vec::new();
        for i in 0..100000i64 {
            let idx = (i * 7919 + c * 104729)
                % 1000000;
            coords.push(vec![idx % 1000 + 1,
                idx / 1000 + 1]);
        }
        let got = max_triangle_area(&coords);
        check = (check * 131
            + (got + 1) % 1000000007)
            % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
