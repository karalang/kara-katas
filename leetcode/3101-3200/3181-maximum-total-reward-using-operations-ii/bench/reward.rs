// Mirror of reward.kara's bench (the ★ arm).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn max_total_reward(mut values: Vec<i64>) -> i64 {
    values.sort();
    values.dedup();
    let largest = values[values.len() - 1] as usize;
    let words = (2 * largest + 63) / 64;
    let mut bits: Vec<u64> = vec![0; words + 1];
    bits[0] = 1;
    for &v in values.iter() {
        let v = v as usize;
        let shift = v % 64;
        for w in (0..(v + 63) / 64).rev() {
            let mut word = bits[w];
            let top = v - 64 * w;
            if top < 64 {
                word &= (1u64 << top) - 1;
            }
            let to = w + v / 64;
            bits[to] |= word << shift;
            if shift > 0 {
                bits[to + 1] |= word >> (64 - shift);
            }
        }
    }
    let mut w = words;
    while bits[w] == 0 {
        w -= 1;
    }
    (64 * w + 63 - bits[w].leading_zeros() as usize) as i64
}

fn main() {
    let mut seed: i64 = 3181;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..2 {
        arrays.push(
            (0..50000)
                .map(|_| 1 + (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 50000)
                .collect(),
        );
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for values in arrays.iter() {
        let reward = max_total_reward(values.clone());
        total += reward;
        check = (check * 31 + reward) % 1000000007;
    }
    println!("2 arrays of 50000 values: reward sum {}, checksum {}", total, check);
}
