// LeetCode #2613 bench -- Rust: the star arm, divide
// and conquer closest pair in rotated coordinates
// u = x + y, v = x - y, where Manhattan distance is
// max(|du|, |dv|). Points are sorted by u and split in
// half; a cross pair that could match or beat the best
// distance has both points within that distance of the
// dividing line in u and of each other in v, so the
// strip around the line needs each point checked only
// against the few following it in v; the recursion
// leaves each segment sorted by v, merged through an
// auxiliary array, so the strip is in v order without
// re-sorting.
// Pruning is <= against the current best, never <, and
// the answer key is the whole (distance, i, j), so a
// tying pair with smaller indices still wins.
// Duplicated points are settled by a scan of the sorted
// order first. O(n log n).
//
// Workload: 10 cases of 16384 points each, a 128x128
// lattice with spacing 64 jittered by 0..31 in both
// coordinates from the LCG, then shuffled. Generation
// is inside the timed region for every implementation.

#[derive(Clone, Copy)]
struct Point {
    x: i64,
    y: i64,
    idx: i64,
}

#[derive(Clone, Copy)]
struct Best {
    dist: i64,
    i: i64,
    j: i64,
}

fn consider(best: &mut Best, p: Point, q: Point) {
    let d = (p.x - q.x).abs() + (p.y - q.y).abs();
    let (a, b) = if p.idx < q.idx {
        (p.idx, q.idx)
    } else {
        (q.idx, p.idx)
    };
    if d < best.dist
        || (d == best.dist
            && (a < best.i || (a == best.i && b < best.j)))
    {
        best.dist = d;
        best.i = a;
        best.j = b;
    }
}

fn u_of(p: Point) -> i64 {
    p.x + p.y
}

fn v_of(p: Point) -> i64 {
    p.x - p.y
}

fn duplicate_pair(points: &[Point]) -> Option<Best> {
    let mut found: Option<Best> = None;
    let mut start = 0;
    while start < points.len() {
        let mut end = start + 1;
        while end < points.len()
            && points[end].x == points[start].x
            && points[end].y == points[start].y
        {
            end += 1;
        }
        if end - start >= 2 {
            let cand = Best {
                dist: 0,
                i: points[start].idx,
                j: points[start + 1].idx,
            };
            match found {
                Some(prev) => {
                    if cand.i < prev.i
                        || (cand.i == prev.i
                            && cand.j < prev.j)
                    {
                        found = Some(cand);
                    }
                }
                None => found = Some(cand),
            }
        }
        start = end;
    }
    found
}


fn v_before(p: Point, q: Point) -> bool {
    if v_of(p) != v_of(q) {
        v_of(p) < v_of(q)
    } else if u_of(p) != u_of(q) {
        u_of(p) < u_of(q)
    } else {
        p.idx < q.idx
    }
}

// points[lo..hi] enters sorted by u, leaves sorted by v.
fn closest(points: &mut [Point], aux: &mut [Point],
           lo: usize, hi: usize, best: &mut Best) {
    if hi - lo <= 3 {
        for a in lo..hi {
            for b in a + 1..hi {
                consider(best, points[a], points[b]);
            }
        }
        for a in lo + 1..hi {
            let key = points[a];
            let mut b = a;
            while b > lo && v_before(key, points[b - 1]) {
                points[b] = points[b - 1];
                b -= 1;
            }
            points[b] = key;
        }
        return;
    }
    let mid = (lo + hi) / 2;
    let line = u_of(points[mid]);
    closest(points, aux, lo, mid, best);
    closest(points, aux, mid, hi, best);
    let (mut i, mut j, mut k) = (lo, mid, lo);
    while i < mid && j < hi {
        if v_before(points[j], points[i]) {
            aux[k] = points[j];
            j += 1;
        } else {
            aux[k] = points[i];
            i += 1;
        }
        k += 1;
    }
    while i < mid {
        aux[k] = points[i];
        i += 1;
        k += 1;
    }
    while j < hi {
        aux[k] = points[j];
        j += 1;
        k += 1;
    }
    points[lo..hi].copy_from_slice(&aux[lo..hi]);
    let strip: Vec<Point> = points[lo..hi]
        .iter()
        .copied()
        .filter(|p| (u_of(*p) - line).abs() <= best.dist)
        .collect();
    for a in 0..strip.len() {
        let mut b = a + 1;
        while b < strip.len()
            && v_of(strip[b]) - v_of(strip[a]) <= best.dist
        {
            consider(best, strip[a], strip[b]);
            b += 1;
        }
    }
}

fn beautiful_pair(nums1: &[i64], nums2: &[i64]) -> (i64, i64) {
    let mut points: Vec<Point> = (0..nums1.len())
        .map(|i| Point {
            x: nums1[i],
            y: nums2[i],
            idx: i as i64,
        })
        .collect();
    points.sort_by(|a, b| {
        u_of(*a)
            .cmp(&u_of(*b))
            .then(v_of(*a).cmp(&v_of(*b)))
            .then(a.idx.cmp(&b.idx))
    });
    if let Some(dup) = duplicate_pair(&points) {
        return (dup.i, dup.j);
    }
    let mut best = Best {
        dist: i64::MAX / 4,
        i: 0,
        j: 0,
    };
    let mut aux = vec![
        Point { x: 0, y: 0, idx: 0 };
        points.len()
    ];
    let n = points.len();
    closest(&mut points, &mut aux, 0, n, &mut best);
    (best.i, best.j)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn fold(check: i64, value: i64) -> i64 {
    (check * 131 + value + 1) % 1000000007
}

fn main() {
    let mut seed: i64 = 2613;
    let mut check: i64 = 0;
    for _ in 0..10 {
        let mut nums1: Vec<i64> = Vec::new();
        let mut nums2: Vec<i64> = Vec::new();
        for a in 0..128 {
            for b in 0..128 {
                nums1.push(a * 64 + next_random(&mut seed) % 32);
                nums2.push(b * 64 + next_random(&mut seed) % 32);
            }
        }
        let mut i = nums1.len() - 1;
        while i > 0 {
            let j = (next_random(&mut seed) % (i as i64 + 1))
                as usize;
            nums1.swap(i, j);
            nums2.swap(i, j);
            i -= 1;
        }
        let (ai, aj) = beautiful_pair(&nums1, &nums2);
        let d = (nums1[ai as usize] - nums1[aj as usize]).abs()
            + (nums2[ai as usize] - nums2[aj as usize]).abs();
        check = fold(check, ai);
        check = fold(check, aj);
        check = fold(check, d);
    }
    println!("10 jittered-lattice cases: checksum {check}");
}
