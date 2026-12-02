// LeetCode #3074 bench -- the ★ arm: the capacities sorted largest
// first and taken until they hold every apple.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn minimum_boxes(apple: &[i64], capacity: &[i64]) -> i64 {
    let mut left: i64 = apple.iter().sum();
    let mut boxes = capacity.to_vec();
    boxes.sort_by(|a, b| b.cmp(a));
    let mut used = 0;
    for c in boxes.iter() {
        if left <= 0 {
            break;
        }
        left -= *c;
        used += 1;
    }
    used
}

fn main() {
    let (count, size, rounds) = (40, 100000, 8);
    let mut seed = 3074;
    let mut cases: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..count {
        let apple: Vec<i64> = (0..size).map(|_| 1 + next_random(&mut seed) % 1000).collect();
        let capacity: Vec<i64> = (0..size)
            .map(|_| 1 + (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 1000000)
            .collect();
        cases.push((apple, capacity));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (apple, capacity) in cases.iter() {
            check = (check * 31 + minimum_boxes(apple, capacity) + round) % 1000000007;
        }
    }
    println!("{} cases of {} packs and boxes, {} rounds: checksum {}", count, size, rounds, check);
}
