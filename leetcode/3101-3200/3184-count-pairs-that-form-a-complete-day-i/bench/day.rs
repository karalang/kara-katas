// Mirror of day.kara's bench (the ★ arm).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn count_complete_day_pairs(hours: &[i64]) -> i64 {
    let n = hours.len();
    let mut pairs = 0;
    for i in 0..n {
        for j in i + 1..n {
            if (hours[i] + hours[j]) % 24 == 0 {
                pairs += 1;
            }
        }
    }
    pairs
}

fn main() {
    let mut seed: i64 = 3184;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..15000 {
        arrays.push(
            (0..100)
                .map(|_| 1 + (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 1000000000)
                .collect(),
        );
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for hours in arrays.iter() {
        let pairs = count_complete_day_pairs(hours);
        total += pairs;
        check = (check * 31 + pairs) % 1000000007;
    }
    println!("15000 arrays of 100 hours: pair sum {}, checksum {}", total, check);
}
