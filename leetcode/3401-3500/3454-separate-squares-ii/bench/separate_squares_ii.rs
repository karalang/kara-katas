// LeetCode #3454 bench -- Rust: the star arm (sweep line over
// y-events, segment tree over compressed x-coordinates for the
// union width, exact piecewise interpolation) on 500 random
// cases from the LCG: 800..1200 squares each, x and y in
// 0..999, side in 1..200. The checksum folds in each answer
// rounded to five decimals, scaled by 10^5.

fn seg_update(cnt: &mut [i64], cov: &mut [i64], xs: &[i64], node: usize,
              l: usize, r: usize, ql: usize, qr: usize, delta: i64) {
    if ql <= l && r <= qr {
        cnt[node] += delta;
    } else {
        let mid = (l + r) / 2;
        if ql < mid {
            seg_update(cnt, cov, xs, node * 2, l, mid, ql, qr, delta);
        }
        if qr > mid {
            seg_update(cnt, cov, xs, node * 2 + 1, mid, r, ql, qr, delta);
        }
    }
    if cnt[node] > 0 {
        cov[node] = xs[r] - xs[l];
    } else if r - l == 1 {
        cov[node] = 0;
    } else {
        cov[node] = cov[node * 2] + cov[node * 2 + 1];
    }
}

fn x_index(xs: &[i64], x: i64) -> usize {
    let mut lo = 0usize;
    let mut hi = xs.len() - 1;
    while lo < hi {
        let mid = (lo + hi) / 2;
        if xs[mid] < x {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }
    lo
}

fn separate_squares_ii(squares: &[[i64; 3]]) -> f64 {
    let mut xs: Vec<i64> = Vec::new();
    for sq in squares {
        xs.push(sq[0]);
        xs.push(sq[0] + sq[2]);
    }
    xs.sort();
    xs.dedup();
    // events: (y, x1 index, x2 index, delta), sorted by height
    let mut events: Vec<(i64, usize, usize, i64)> = Vec::new();
    for sq in squares {
        let x1 = x_index(&xs, sq[0]);
        let x2 = x_index(&xs, sq[0] + sq[2]);
        events.push((sq[1], x1, x2, 1));
        events.push((sq[1] + sq[2], x1, x2, -1));
    }
    events.sort();
    let m = xs.len() - 1;
    let mut cnt = vec![0i64; 4 * m + 4];
    let mut cov = vec![0i64; 4 * m + 4];
    // slabs: (bottom, top, union width) with constant width
    let mut slabs: Vec<(i64, i64, i64)> = Vec::new();
    let mut total: f64 = 0.0;
    let mut i = 0usize;
    while i < events.len() {
        let y = events[i].0;
        while i < events.len() && events[i].0 == y {
            seg_update(&mut cnt, &mut cov, &xs, 1, 0, m,
                       events[i].1, events[i].2, events[i].3);
            i += 1;
        }
        if i < events.len() {
            let width = cov[1];
            let next_y = events[i].0;
            if width > 0 && next_y > y {
                slabs.push((y, next_y, width));
                total += width as f64 * (next_y - y) as f64;
            }
        }
    }
    let target = total / 2.0;
    let mut seen: f64 = 0.0;
    for &(y0, y1, width) in &slabs {
        let area = width as f64 * (y1 - y0) as f64;
        if seen + area >= target {
            return y0 as f64 + (target - seen) / width as f64;
        }
        seen += area;
    }
    0.0
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3454;
    let mut check: i64 = 0;
    for _ in 0..500 {
        let n = 800 + next_random(&mut seed) % 401;
        let mut squares: Vec<[i64; 3]> = Vec::new();
        for _ in 0..n {
            let x = next_random(&mut seed) % 1000;
            let y = next_random(&mut seed) % 1000;
            let l = 1 + next_random(&mut seed) % 200;
            squares.push([x, y, l]);
        }
        let ans = separate_squares_ii(&squares);
        check = (check * 131 + (ans * 100000.0 + 0.5) as i64) % 1000000007;
    }
    println!("500 random cases: checksum {}", check);
}
