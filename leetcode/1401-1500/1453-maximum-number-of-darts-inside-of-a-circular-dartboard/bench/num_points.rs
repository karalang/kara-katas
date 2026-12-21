// LeetCode #1453 bench -- Rust: pair-defined centers, same workload.
fn count_inside(points: &[(i32, i32)], cx: f64, cy: f64, r: f64) -> i64 {
    points.iter().filter(|&&(x, y)| {
        let dx = x as f64 - cx;
        let dy = y as f64 - cy;
        dx * dx + dy * dy <= r * r + 1e-9
    }).count() as i64
}
fn num_points(points: &[(i32, i32)], r: i32) -> i64 {
    let rf = r as f64;
    let mut best = 0i64;
    for (i, &(xi, yi)) in points.iter().enumerate() {
        best = best.max(count_inside(points, xi as f64, yi as f64, rf));
        for (j, &(xj, yj)) in points.iter().enumerate() {
            if i == j { continue; }
            let dx = (xj - xi) as f64;
            let dy = (yj - yi) as f64;
            let dist = (dx * dx + dy * dy).sqrt();
            if dist > 2.0 * rf || dist == 0.0 { continue; }
            let h = (rf * rf - dist * dist / 4.0).sqrt();
            let mx = (xi + xj) as f64 / 2.0;
            let my = (yi + yj) as f64 / 2.0;
            let ox = -dy / dist * h;
            let oy = dx / dist * h;
            best = best.max(count_inside(points, mx + ox, my + oy, rf));
            best = best.max(count_inside(points, mx - ox, my - oy, rf));
        }
    }
    best
}
fn main() {
    let mut seed: i64 = 1453;
    let mut check: i64 = 0;
    for _ in 0..100 {
        let mut points = Vec::with_capacity(60);
        for _ in 0..60 {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            let x = ((seed / 65536) % 51) as i32;
            seed = (seed * 1103515245 + 12345) % 2147483648;
            let y = ((seed / 65536) % 51) as i32;
            points.push((x, y));
        }
        check = (check * 131 + num_points(&points, 10)) % 1000000007;
    }
    println!("100 rounds of 60 points: checksum {}", check);
}
