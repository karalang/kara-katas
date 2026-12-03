// Mirror of points.kara (the ★ arm) and its bench.

fn maximum_points(enemy_energies: &[i64], current_energy: i64) -> i64 {
    let weakest = *enemy_energies.iter().min().unwrap();
    if current_energy < weakest {
        return 0;
    }
    let sum: i64 = enemy_energies.iter().sum();
    (current_energy + sum - weakest) / weakest
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3207;
    let mut cases: Vec<(Vec<i64>, i64)> = Vec::new();
    for _ in 0..20 {
        let enemies: Vec<i64> = (0..100000).map(|_| 1 + (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 1000000000).collect();
        let energy = (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 1000000001;
        cases.push((enemies, energy));
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..100 {
        for (enemies, energy) in cases.iter() {
            let points = maximum_points(enemies, *energy);
            total += points;
            check = (check * 31 + points) % 1000000007;
        }
    }
    println!("20 cases of 100000 enemies, 100 rounds: point sum {}, checksum {}", total, check);
}
