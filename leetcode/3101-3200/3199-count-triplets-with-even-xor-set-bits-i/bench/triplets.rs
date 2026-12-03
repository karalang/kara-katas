// Mirror of triplets.kara (the ★ arm) and its bench.

fn split(values: &[i64]) -> (i64, i64) {
    let odd = values.iter().filter(|v| v.count_ones() % 2 == 1).count() as i64;
    (values.len() as i64 - odd, odd)
}

fn triplet_count(a: &[i64], b: &[i64], c: &[i64]) -> i64 {
    let (a_even, a_odd) = split(a);
    let (b_even, b_odd) = split(b);
    let (c_even, c_odd) = split(c);
    a_even * b_even * c_even + a_even * b_odd * c_odd + a_odd * b_even * c_odd + a_odd * b_odd * c_even
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3199;
    let mut triples: Vec<(Vec<i64>, Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..2000 {
        let a: Vec<i64> = (0..100).map(|_| next_random(&mut seed) % 101).collect();
        let b: Vec<i64> = (0..100).map(|_| next_random(&mut seed) % 101).collect();
        let c: Vec<i64> = (0..100).map(|_| next_random(&mut seed) % 101).collect();
        triples.push((a, b, c));
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..60 {
        for (a, b, c) in triples.iter() {
            let count = triplet_count(a, b, c);
            total += count;
            check = (check * 31 + count) % 1000000007;
        }
    }
    println!("2000 triples of 100 values, 60 rounds: count sum {}, checksum {}", total, check);
}
