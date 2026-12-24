// LeetCode #1924 bench -- Rust: the star arm (deterministic
// incremental minimum enclosing circle) on 2000 rounds of 2000
// points with coordinates 0..1000 from the LCG, same formulas in
// the same order as the Kara arm.

fn dist(px: f64, py: f64, cx: f64, cy: f64) -> f64 {
    let dx = px - cx;
    let dy = py - cy;
    (dx * dx + dy * dy).sqrt()
}

fn pair_circle(ax: f64, ay: f64, bx: f64, by: f64) -> [f64; 3] {
    let cx = (ax + bx) / 2.0;
    let cy = (ay + by) / 2.0;
    let r = dist(ax, ay, bx, by) / 2.0;
    [cx, cy, r]
}

fn circum_circle(ax: f64, ay: f64, bx: f64, by: f64, px: f64, py: f64) -> [f64; 3] {
    let d = 2.0 * (ax * (by - py) + bx * (py - ay) + px * (ay - by));
    if d.abs() < 0.000000000001 {
        return [0.0, 0.0, -1.0];
    }
    let a2 = ax * ax + ay * ay;
    let b2 = bx * bx + by * by;
    let p2 = px * px + py * py;
    let cx = (a2 * (by - py) + b2 * (py - ay) + p2 * (ay - by)) / d;
    let cy = (a2 * (px - bx) + b2 * (ax - px) + p2 * (bx - ax)) / d;
    let r = dist(ax, ay, cx, cy);
    [cx, cy, r]
}

fn circle3(
    ax: f64, ay: f64, bx: f64, by: f64, px: f64, py: f64,
    trees: &[(f64, f64)], upto: usize,
) -> [f64; 3] {
    let circ = circum_circle(ax, ay, bx, by, px, py);
    let ab2 = (ax - bx) * (ax - bx) + (ay - by) * (ay - by);
    let ap2 = (ax - px) * (ax - px) + (ay - py) * (ay - py);
    let bp2 = (bx - px) * (bx - px) + (by - py) * (by - py);
    let obtuse = bp2 > ab2 + ap2 + 0.000000000001
        || ap2 > ab2 + bp2 + 0.000000000001
        || ab2 > ap2 + bp2 + 0.000000000001;
    if circ[2] >= 0.0 && !obtuse {
        return circ;
    }
    let mut best = [0.0, 0.0, -1.0];
    let cand1 = pair_circle(ax, ay, bx, by);
    if dist(px, py, cand1[0], cand1[1]) <= cand1[2] + 0.000000001
        && (best[2] < 0.0 || cand1[2] < best[2])
    {
        best = cand1;
    }
    let cand2 = pair_circle(ax, ay, px, py);
    if dist(bx, by, cand2[0], cand2[1]) <= cand2[2] + 0.000000001
        && (best[2] < 0.0 || cand2[2] < best[2])
    {
        best = cand2;
    }
    let cand3 = pair_circle(bx, by, px, py);
    if dist(ax, ay, cand3[0], cand3[1]) <= cand3[2] + 0.000000001
        && (best[2] < 0.0 || cand3[2] < best[2])
    {
        best = cand3;
    }
    if circ[2] < 0.0 {
        return best;
    }
    for q in 0..upto {
        if dist(trees[q].0, trees[q].1, best[0], best[1]) > best[2] + 0.000000001 {
            return circ;
        }
    }
    best
}

fn erect_fence_ii(trees: &[(f64, f64)]) -> [f64; 3] {
    if trees.is_empty() {
        return [0.0, 0.0, 0.0];
    }
    let mut cx = 0.0;
    let mut cy = 0.0;
    let mut r = 0.0;
    for i in 0..trees.len() {
        let pi = trees[i];
        if dist(pi.0, pi.1, cx, cy) <= r + 0.000000001 {
            continue;
        }
        cx = pi.0;
        cy = pi.1;
        r = 0.0;
        for j in 0..i {
            let pj = trees[j];
            if dist(pj.0, pj.1, cx, cy) <= r + 0.000000001 {
                continue;
            }
            let pair = pair_circle(pi.0, pi.1, pj.0, pj.1);
            cx = pair[0];
            cy = pair[1];
            r = pair[2];
            for k in 0..j {
                let pk = trees[k];
                if dist(pk.0, pk.1, cx, cy) <= r + 0.000000001 {
                    continue;
                }
                let c = circle3(pi.0, pi.1, pj.0, pj.1, pk.0, pk.1, trees, j);
                cx = c[0];
                cy = c[1];
                r = c[2];
            }
        }
    }
    [cx, cy, r]
}

fn main() {
    let mut seed: i64 = 1924;
    let mut check: i64 = 0;
    for _ in 0..2000 {
        let mut trees: Vec<(f64, f64)> = Vec::new();
        for _ in 0..2000 {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            let x = ((seed / 65536) % 1001) as f64;
            seed = (seed * 1103515245 + 12345) % 2147483648;
            let y = ((seed / 65536) % 1001) as f64;
            trees.push((x, y));
        }
        for v in erect_fence_ii(&trees) {
            check = (check * 131 + (v * 1000.0 + 0.5) as i64 + 100000) % 1000000007;
        }
    }
    println!("2000 rounds of 2000 points: checksum {}", check);
}
