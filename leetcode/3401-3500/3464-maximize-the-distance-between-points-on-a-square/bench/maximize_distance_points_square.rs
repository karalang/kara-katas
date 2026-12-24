// LeetCode #3464 bench -- Rust: the star arm (perimeter
// coordinates, binary search on d, greedy circular jumps
// on the doubled array) on 50 random cases of 15000
// boundary points on a side-1000000000 square at k = 25,
// points drawn as perimeter coordinates from the LCG
// (three draws combined per coordinate). The checksum
// folds in each answer.

fn lower_bound(vals: &[i64], target: i64, lo: i64, hi: i64) -> i64 {
    let mut lo = lo;
    let mut hi = hi;
    while lo < hi {
        let mid = (lo + hi) / 2;
        if vals[mid as usize] < target {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }
    lo
}

fn feasible(coords: &[i64], doubled: &[i64], side: i64, k: i64, d: i64) -> bool {
    if d <= 0 {
        return true;
    }
    let n = coords.len() as i64;
    let mut start: i64 = 0;
    while start == 0 || (start < n && coords[start as usize] - coords[0] < d) {
        let mut cur = start;
        let mut ok = true;
        for _ in 0..k - 1 {
            cur = lower_bound(doubled, doubled[cur as usize] + d, cur + 1, start + n);
            if cur >= start + n {
                ok = false;
                break;
            }
        }
        if ok && doubled[cur as usize] + d <= doubled[start as usize] + 4 * side {
            return true;
        }
        start += 1;
    }
    false
}

fn max_distance(side: i64, points: &[Vec<i64>], k: i64) -> i64 {
    let mut coords: Vec<i64> = Vec::new();
    for pt in points {
        let (x, y) = (pt[0], pt[1]);
        if y == 0 {
            coords.push(x);
        } else if x == side {
            coords.push(side + y);
        } else if y == side {
            coords.push(3 * side - x);
        } else {
            coords.push(4 * side - y);
        }
    }
    coords.sort();
    let n = coords.len() as i64;
    let doubled: Vec<i64> = (0..2 * n)
        .map(|i| coords[(i % n) as usize] + if i < n { 0 } else { 4 * side })
        .collect();
    let mut lo: i64 = 0;
    let mut hi = 4 * side / k;
    if hi > side {
        hi = side;
    }
    hi += 1;
    while hi - lo > 1 {
        let mid = (lo + hi) / 2;
        if feasible(&coords, &doubled, side, k, mid) {
            lo = mid;
        } else {
            hi = mid;
        }
    }
    lo
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn point_at(side: i64, p: i64) -> Vec<i64> {
    if p < side {
        vec![p, 0]
    } else if p < 2 * side {
        vec![side, p - side]
    } else if p < 3 * side {
        vec![3 * side - p, side]
    } else {
        vec![0, 4 * side - p]
    }
}

fn main() {
    let mut seed: i64 = 3464;
    let mut check: i64 = 0;
    for _case in 0..50 {
        let mut points: Vec<Vec<i64>> = Vec::new();
        for _i in 0..15000 {
            let a = next_random(&mut seed);
            let b = next_random(&mut seed);
            let c = next_random(&mut seed);
            let p = ((a * 32768 + b) * 32768 + c) % 4000000000;
            points.push(point_at(1000000000, p));
        }
        check = (check * 131 + max_distance(1000000000, &points, 25)) % 1000000007;
    }
    println!("50 random cases: checksum {}", check);
}
