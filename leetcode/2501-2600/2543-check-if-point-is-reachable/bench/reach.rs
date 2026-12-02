// LeetCode #2543 bench, Rust: the ★ arm (the gcd by Euclid, then one bit
// set) over 1000000 points, 10 passes.

fn gcd(mut a: i64, mut b: i64) -> i64 {
    while b != 0 {
        (a, b) = (b, a % b);
    }
    a
}

fn is_reachable(x: i64, y: i64) -> bool {
    gcd(x, y).count_ones() == 1
}

fn main() {
    let mut seed: i64 = 2543;
    let mut next_random = || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    let mut points: Vec<(i64, i64)> = Vec::new();
    for _ in 0..1000000 {
        let a = next_random();
        let x = (a * 32768 + next_random()) % 1000000000 + 1;
        let b = next_random();
        let y = (b * 32768 + next_random()) % 1000000000 + 1;
        points.push((x, y));
    }
    let n = points.len() as i64;
    let mut check: i64 = 0;
    for pass in 0..10 {
        let start = check % n;
        for i in 0..n {
            let (x, y) = points[((start + i) % n) as usize];
            let r = if is_reachable(x, y) { 1 } else { 0 };
            check = (check * 3 + r + pass) % 1000000007;
        }
    }
    println!("10 passes over 1000000 points: checksum {}", check);
}
