// Mirror of damage.kara's bench (the ★ arm).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn maximum_total_damage(power: &[i64]) -> i64 {
    let mut sorted = power.to_vec();
    sorted.sort();
    let mut damage: Vec<i64> = Vec::new();
    let mut total: Vec<i64> = Vec::new();
    for &p in sorted.iter() {
        if !damage.is_empty() && damage[damage.len() - 1] == p {
            let last = total.len() - 1;
            total[last] += p;
        } else {
            damage.push(p);
            total.push(p);
        }
    }
    let m = damage.len();
    let mut best: Vec<i64> = vec![0; m + 1];
    let mut j = 0;
    for i in 0..m {
        while damage[j] < damage[i] - 2 {
            j += 1;
        }
        best[i + 1] = best[i].max(best[j] + total[i]);
    }
    best[m]
}

fn main() {
    let mut seed: i64 = 3186;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for t in 0..12 {
        let top = if t % 2 == 0 { 1000000000 } else { 100000 };
        arrays.push(
            (0..100000)
                .map(|_| 1 + (next_random(&mut seed) * 32768 + next_random(&mut seed)) % top)
                .collect(),
        );
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..8 {
        for power in arrays.iter() {
            let damage = maximum_total_damage(power);
            total += damage;
            check = (check * 31 + damage) % 1000000007;
        }
    }
    println!("12 arrays of 100000 spells, 8 rounds: damage sum {}, checksum {}", total, check);
}
