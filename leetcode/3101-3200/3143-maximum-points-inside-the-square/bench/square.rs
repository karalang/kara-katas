// LeetCode #3143 -- the ★ arm in Rust: each letter's nearest radius
// max(|x|, |y|) kept, the least second radius is the limit, and the
// answer is the points strictly inside it.

fn max_points_inside_square(points: &[[i64; 2]], s: &[u8]) -> i64 {
    let none = i64::MAX;
    let mut nearest = vec![none; 26];
    let mut limit = none;
    for (i, point) in points.iter().enumerate() {
        let radius = point[0].abs().max(point[1].abs());
        let tag = (s[i] - b'a') as usize;
        if radius < nearest[tag] {
            limit = limit.min(nearest[tag]);
            nearest[tag] = radius;
        } else {
            limit = limit.min(radius);
        }
    }
    points.iter().filter(|p| p[0].abs().max(p[1].abs()) < limit).count() as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn coordinate(limit: i64, seed: &mut i64) -> i64 {
    let a = next_random(seed);
    let b = next_random(seed);
    (a * 32768 + b) % (2 * limit + 1) - limit
}

fn main() {
    let mut seed = 3143i64;
    let mut cases: Vec<(Vec<[i64; 2]>, Vec<u8>)> = Vec::new();
    for _ in 0..8 {
        let mut points: Vec<[i64; 2]> = Vec::new();
        let mut s: Vec<u8> = Vec::new();
        for _ in 0..100000 {
            let x = coordinate(1000000000, &mut seed);
            let y = coordinate(1000000000, &mut seed);
            points.push([x, y]);
            s.push(b'a' + (next_random(&mut seed) % 26) as u8);
        }
        cases.push((points, s));
    }
    let mut check = 0i64;
    for _ in 0..8 {
        for (points, s) in cases.iter() {
            check = (check * 31 + max_points_inside_square(points, s)) % 1000000007;
        }
    }
    println!("8 cases of 100000 points, 8 rounds: checksum {check}");
}
