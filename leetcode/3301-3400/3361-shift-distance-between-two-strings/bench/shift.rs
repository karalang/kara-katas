// LeetCode #3361 -- the bench in Rust, the ★ arm: prefix sums of the
// costs over the alphabet laid out twice, each letter taking the cheaper
// way round.

fn shift_distance(s: &str, t: &str, next_cost: &Vec<i64>, previous_cost: &Vec<i64>) -> i64 {
    let mut forward = vec![0i64; 53];
    let mut backward = vec![0i64; 53];
    for i in 0..52 {
        forward[i + 1] = forward[i] + next_cost[i % 26];
        backward[i + 1] = backward[i] + previous_cost[i % 26];
    }
    let mut total = 0;
    for (&a, &b) in s.as_bytes().iter().zip(t.as_bytes().iter()) {
        let x = (a - b'a') as usize;
        let y = (b - b'a') as usize;
        let up = forward[if y < x { y + 26 } else { y }] - forward[x];
        let down = backward[if x < y { x + 27 } else { x + 1 }] - backward[y + 1];
        total += up.min(down);
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // two strings of 10^5 random letters, the constraints' most, and two
    // rows of costs to 10^9, drawn once; then 240 rounds, the r-th with
    // the costs moved r letters on
    let mut seed: i64 = 3361;
    let n = 100000;
    let s: String = (0..n).map(|_| (b'a' + (next_random(&mut seed) % 26) as u8) as char).collect();
    let t: String = (0..n).map(|_| (b'a' + (next_random(&mut seed) % 26) as u8) as char).collect();
    let next_cost: Vec<i64> = (0..26).map(|_| (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 1000000001).collect();
    let previous_cost: Vec<i64> = (0..26).map(|_| (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 1000000001).collect();
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..240 {
        let nexts: Vec<i64> = (0..26).map(|j| next_cost[(j + r) % 26]).collect();
        let previous: Vec<i64> = (0..26).map(|j| previous_cost[(j + r) % 26]).collect();
        let got = shift_distance(&s, &t, &nexts, &previous);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    println!("240 rounds over 100000 letters: sum {}, checksum {}", total, check);
}
