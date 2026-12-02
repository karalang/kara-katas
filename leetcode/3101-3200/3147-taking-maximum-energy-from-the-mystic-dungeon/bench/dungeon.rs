// LeetCode #3147 -- the ★ arm in Rust: the energy gained starting from
// i is energy[i] plus the energy gained starting from i + k, filled in
// one pass from the end, the largest kept.

fn maximum_energy(energy: &[i64], k: usize) -> i64 {
    let n = energy.len();
    let mut gained = vec![0i64; n];
    let mut best = i64::MIN;
    for i in (0..n).rev() {
        gained[i] = energy[i] + if i + k < n { gained[i + k] } else { 0 };
        best = best.max(gained[i]);
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let jumps = [1usize, 2, 7, 64, 317, 1000, 50000, 99999];
    let mut seed = 3147i64;
    let mut dungeons: Vec<Vec<i64>> = Vec::new();
    for _ in 0..8 {
        dungeons.push((0..100000).map(|_| next_random(&mut seed) % 2001 - 1000).collect());
    }
    let mut check = 0i64;
    for _ in 0..40 {
        for d in 0..8 {
            check = (check * 31 + maximum_energy(&dungeons[d], jumps[d]) + 1000) % 1000000007;
        }
    }
    println!("8 dungeons of 100000 energies, 40 rounds: checksum {check}");
}
