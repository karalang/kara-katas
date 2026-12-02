// LeetCode #3075 bench -- the ★ arm: the happiest k, chosen happiest
// first, each worth its happiness less its turn and never below 0.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn maximum_happiness_sum(happiness: &[i64], k: i64) -> i64 {
    let mut sorted = happiness.to_vec();
    sorted.sort_by(|a, b| b.cmp(a));
    let mut sum = 0;
    for i in 0..k {
        sum += (sorted[i as usize] - i).max(0);
    }
    sum
}

fn main() {
    let (count, size, rounds) = (20, 200000i64, 4);
    let mut seed = 3075;
    let mut cases: Vec<(Vec<i64>, i64)> = Vec::new();
    for _ in 0..count {
        let happiness: Vec<i64> = (0..size)
            .map(|_| 1 + (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 100000000)
            .collect();
        let k = 1 + next_random(&mut seed) % size;
        cases.push((happiness, k));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (happiness, k) in cases.iter() {
            check = (check * 31 + maximum_happiness_sum(happiness, *k) % 1000000007 + round) % 1000000007;
        }
    }
    println!("{} cases of {} children, {} rounds: checksum {}", count, size, rounds, check);
}
