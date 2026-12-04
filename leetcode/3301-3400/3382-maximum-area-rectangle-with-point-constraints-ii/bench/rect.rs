// LeetCode #3382 bench -- mirrors rect.kara: the points swept column by
// column, a Fenwick tree over the y ranks counting the points passed, and
// a HashMap keeping each pair of points next to each other in a column,
// with the count between them when last seen.

use std::collections::{HashMap, HashSet};

fn add(tree: &mut Vec<i64>, rank: usize) {
    let mut i = rank + 1;
    while i < tree.len() {
        tree[i] += 1;
        i += i & i.wrapping_neg();
    }
}

fn below(tree: &[i64], rank: usize) -> i64 {
    let mut i = rank;
    let mut sum = 0;
    while i > 0 {
        sum += tree[i];
        i -= i & i.wrapping_neg();
    }
    sum
}

fn max_rectangle_area(x_coord: &[i64], y_coord: &[i64]) -> i64 {
    let n = x_coord.len();
    let mut ys = y_coord.to_vec();
    ys.sort();
    ys.dedup();
    let mut order: Vec<usize> = (0..n).collect();
    order.sort_by_key(|&i| (x_coord[i], y_coord[i]));
    let mut tree = vec![0i64; ys.len() + 1];
    let mut last: HashMap<(usize, usize), (i64, i64)> = HashMap::new();
    let mut best: Option<i64> = None;
    let mut start = 0;
    while start < n {
        let x = x_coord[order[start]];
        let mut end = start;
        while end < n && x_coord[order[end]] == x {
            end += 1;
        }
        let column: Vec<usize> = order[start..end].iter().map(|&i| ys.partition_point(|&y| y < y_coord[i])).collect();
        for k in 1..column.len() {
            let (lo, hi) = (column[k - 1], column[k]);
            if let Some(&(x0, seen)) = last.get(&(lo, hi)) {
                if below(&tree, hi + 1) - below(&tree, lo) == seen {
                    let area = (x - x0) * (ys[hi] - ys[lo]);
                    best = Some(best.map_or(area, |b| b.max(area)));
                }
            }
        }
        for &rank in &column {
            add(&mut tree, rank);
        }
        for k in 1..column.len() {
            let (lo, hi) = (column[k - 1], column[k]);
            last.insert((lo, hi), (x, below(&tree, hi + 1) - below(&tree, lo)));
        }
        start = end;
    }
    best.unwrap_or(-1)
}

// ---- the bench --------------------------------------------------------

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 2 * 10^5 points, the constraints' most, a fifth of the places on a
    // 1000 by 1000 lattice 80000 apart, drawn once; then 5 rounds, the
    // r-th moving one point off the lattice to a y of its own and
    // answering again
    let mut seed = 3382;
    let n = 200000;
    let mut seen: HashSet<(i64, i64)> = HashSet::new();
    let mut xs: Vec<i64> = Vec::new();
    let mut ys: Vec<i64> = Vec::new();
    while xs.len() < n {
        let a = next_random(&mut seed) % 1000 * 80000;
        let b = next_random(&mut seed) % 1000 * 80000;
        if seen.insert((a, b)) {
            xs.push(a);
            ys.push(b);
        }
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..5i64 {
        let i = ((7919 * r + total % 1000) % n as i64) as usize;
        ys[i] = ys[i] / 80000 * 80000 + 1 + r;
        let got = max_rectangle_area(&xs, &ys);
        total += got;
        check = (check * 31 + got % 1000000007 + 1) % 1000000007;
    }
    println!("5 rounds over 200000 points: sum {}, checksum {}", total, check);
}
