// Mirror of day.kara's bench (the ★ arm).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn count_complete_day_pairs(hours: &[i64]) -> i64 {
    let mut seen = [0i64; 24];
    let mut pairs = 0;
    for &h in hours.iter() {
        let r = (h % 24) as usize;
        pairs += seen[(24 - r) % 24];
        seen[r] += 1;
    }
    pairs
}

fn main() {
    let mut seed: i64 = 3185;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..3 {
        arrays.push(
            (0..500000)
                .map(|_| 1 + (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 1000000000)
                .collect(),
        );
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..32 {
        for hours in arrays.iter() {
            let pairs = count_complete_day_pairs(hours);
            total += pairs;
            check = (check * 31 + pairs) % 1000000007;
        }
    }
    println!("3 arrays of 500000 hours, 32 rounds: pair sum {}, checksum {}", total, check);
}
