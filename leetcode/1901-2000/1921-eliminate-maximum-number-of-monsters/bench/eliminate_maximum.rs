// LeetCode #1921: Eliminate Maximum Number of Monsters -- bench: the ★ arm
// over 20 games of 10^5 monsters built once, 200 calls

fn eliminate_maximum(dist: &[i64], speed: &[i64]) -> i64 {
    let mut arrival: Vec<i64> = dist.iter().zip(speed.iter()).map(|(&d, &s)| (d + s - 1) / s).collect();
    arrival.sort_unstable();
    for (i, &a) in arrival.iter().enumerate() {
        if a <= i as i64 {
            return i as i64;
        }
    }
    arrival.len() as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn game(seed: &mut i64, n: i64) -> (Vec<i64>, Vec<i64>) {
    let mut speed: Vec<i64> = Vec::new();
    let mut dist: Vec<i64> = Vec::new();
    for i in 0..n {
        let s = 1 + next_random(seed) % 10;
        speed.push(s);
        dist.push((i + 1) * s + next_random(seed) % s);
    }
    for i in (1..n).rev() {
        let j = next_random(seed) % (i + 1);
        speed.swap(i as usize, j as usize);
        dist.swap(i as usize, j as usize);
    }
    let early = (next_random(seed) % n) as usize;
    dist[early] = 1 + next_random(seed) % dist[early];
    (dist, speed)
}

fn main() {
    let mut seed = 1921;
    let mut games: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..20 {
        games.push(game(&mut seed, 100000));
    }
    let mut check: i64 = 0;
    for i in 0..200i64 {
        let g = &games[((check + i) % 20) as usize];
        check = (check * 31 + eliminate_maximum(&g.0, &g.1)) % 1000000007;
    }
    println!("200 calls: checksum {}", check);
}
