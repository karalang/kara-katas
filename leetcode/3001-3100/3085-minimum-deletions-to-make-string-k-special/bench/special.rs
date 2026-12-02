// LeetCode #3085 bench -- the ★ arm's mirror: each present count tried as
// the floor; fewer copies go whole, more than floor + k are cut to it.

fn minimum_deletions(word: &[u8], k: i64) -> i64 {
    let mut counts = [0i64; 26];
    for &b in word {
        counts[(b - b'a') as usize] += 1;
    }
    let mut best = word.len() as i64;
    for &floor in counts.iter() {
        if floor == 0 {
            continue;
        }
        let mut deleted = 0;
        for &f in counts.iter() {
            if f < floor {
                deleted += f;
            } else if f > floor + k {
                deleted += f - floor - k;
            }
        }
        best = best.min(deleted);
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size, rounds) = (8usize, 500000usize, 12usize);
    let letters = b"abcdefghijklmnopqrstuvwxyz";
    let mut seed: i64 = 3085;
    let mut cases: Vec<Vec<u8>> = Vec::new();
    for _ in 0..count {
        let s: Vec<u8> = (0..size)
            .map(|_| {
                let a = next_random(&mut seed) % 26;
                let b = next_random(&mut seed) % 26;
                letters[a.min(b) as usize]
            })
            .collect();
        cases.push(s);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (i, s) in cases.iter().enumerate() {
            let k = ((i * 1000 + round * 7919) % 50000) as i64;
            check = (check * 31 + minimum_deletions(s, k)) % 1000000007;
        }
    }
    println!("{} strings of {} letters, {} rounds: checksum {}", count, size, rounds, check);
}
