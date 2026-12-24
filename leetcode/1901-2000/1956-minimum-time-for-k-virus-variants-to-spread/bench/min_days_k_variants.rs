// LeetCode #1956 bench -- Rust: the star arm (bounding-box cells,
// k-th smallest distance by sorting a reused buffer) on 20 rounds
// of 50 points with coordinates in 1..100 from the LCG, k drawn
// from 1..50 after each round's points.
fn min_days_k_variants(points: &[[i64; 2]], k: i64) -> i64 {
    let n = points.len();
    let mut min_x = points[0][0];
    let mut max_x = points[0][0];
    let mut min_y = points[0][1];
    let mut max_y = points[0][1];
    for i in 1..n {
        if points[i][0] < min_x {
            min_x = points[i][0];
        }
        if points[i][0] > max_x {
            max_x = points[i][0];
        }
        if points[i][1] < min_y {
            min_y = points[i][1];
        }
        if points[i][1] > max_y {
            max_y = points[i][1];
        }
    }
    let mut dist: Vec<i64> = vec![0; n];
    let mut best: i64 = 1000000;
    for x in min_x..max_x + 1 {
        for y in min_y..max_y + 1 {
            for i in 0..n {
                dist[i] = (x - points[i][0]).abs() + (y - points[i][1]).abs();
            }
            dist.sort();
            if dist[(k - 1) as usize] < best {
                best = dist[(k - 1) as usize];
            }
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 1956;
    let mut check: i64 = 0;
    for _ in 0..20 {
        let mut points: Vec<[i64; 2]> = Vec::new();
        for _ in 0..50 {
            let x = 1 + next_random(&mut seed) % 100;
            let y = 1 + next_random(&mut seed) % 100;
            points.push([x, y]);
        }
        let k = 1 + next_random(&mut seed) % 50;
        let got = min_days_k_variants(&points, k);
        check = (check * 131 + got) % 1000000007;
    }
    println!("20 rounds of 50 points: checksum {}", check);
}
