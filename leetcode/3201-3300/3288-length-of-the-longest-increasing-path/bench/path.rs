// LeetCode #3288 -- the bench, in Rust, the same as path.kara: the points
// below and left of point k and those above and right of it, each
// reduced to its longest increasing subsequence by patience sorting on y
// after a sort by x with ties by y falling; the answer is the two plus
// one.

fn longest_chain(mut points: Vec<(i64, i64)>) -> i64 {
    points.sort_by(|a, b| if a.0 != b.0 { a.0.cmp(&b.0) } else { b.1.cmp(&a.1) });
    let mut tails: Vec<i64> = Vec::new();
    for &(_, y) in points.iter() {
        let place = tails.partition_point(|&t| t < y);
        if place == tails.len() {
            tails.push(y);
        } else {
            tails[place] = y;
        }
    }
    tails.len() as i64
}

fn max_path_length(coordinates: &Vec<Vec<i64>>, k: usize) -> i64 {
    let (kx, ky) = (coordinates[k][0], coordinates[k][1]);
    let mut before: Vec<(i64, i64)> = Vec::new();
    let mut after: Vec<(i64, i64)> = Vec::new();
    for point in coordinates.iter() {
        let (x, y) = (point[0], point[1]);
        if x < kx && y < ky {
            before.push((x, y));
        } else if x > kx && y > ky {
            after.push((x, y));
        }
    }
    longest_chain(before) + 1 + longest_chain(after)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 10 sets of 100000 points, the constraints' most: x distinct by
    // construction and out of order, y up to 10^9, each asked for 8 k
    // drawn among them, all drawn before any is answered
    let mut seed = 3288i64;
    let mut sets: Vec<(Vec<Vec<i64>>, Vec<usize>)> = Vec::new();
    for _ in 0..10 {
        let mut points: Vec<Vec<i64>> = Vec::new();
        for i in 0..100000i64 {
            let x = (i * 7919) % 100000 * 10000 + next_random(&mut seed) % 10000;
            let y = (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 1000000000;
            points.push(vec![x, y]);
        }
        let ks: Vec<usize> = (0..8).map(|_| (next_random(&mut seed) % 100000) as usize).collect();
        sets.push((points, ks));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for (points, ks) in sets.iter() {
        for &k in ks.iter() {
            let length = max_path_length(points, k);
            total += length;
            check = (check * 31 + length) % 1000000007;
        }
    }
    println!("10 sets of 100000 points, 8 k each: length sum {}, checksum {}", total, check);
}
