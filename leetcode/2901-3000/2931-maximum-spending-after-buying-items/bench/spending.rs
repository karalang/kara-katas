// LeetCode #2931: Maximum Spending After Buying Items -- the bench's
// Rust mirror (see spending.kara).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn max_spending(values: &[Vec<i64>]) -> i64 {
    let mut all: Vec<i64> = values.iter().flat_map(|row| row.iter().cloned()).collect();
    all.sort();
    let mut total = 0;
    for (d, v) in all.iter().enumerate() {
        total += v * (d as i64 + 1);
    }
    total
}

fn main() {
    let (count, rounds) = (40usize, 10i64);
    let mut seed = 2931i64;
    let mut grids: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..count {
        let mut values = Vec::new();
        for _ in 0..10 {
            let mut row: Vec<i64> = (0..10000)
                .map(|_| {
                    let hi = next_random(&mut seed);
                    1 + (hi * 32768 + next_random(&mut seed)) % 1000000
                })
                .collect();
            row.sort();
            row.reverse();
            values.push(row);
        }
        grids.push(values);
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for values in &grids {
            check = (check * 31 + max_spending(values) % 1000000007 + round) % 1000000007;
        }
    }
    println!("{count} grids of 10 x 10000, {rounds} rounds: checksum {check}");
}
