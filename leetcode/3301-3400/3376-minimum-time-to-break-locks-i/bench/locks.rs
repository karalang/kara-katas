// LeetCode #3376 -- the bench in Rust, the ★ arm: breaking a lock of
// strength s with factor x takes ceil(s / x) minutes, and the factor after
// j locks is 1 + j k; a table over the subsets of locks broken, each
// holding the least time to break them.

fn find_minimum_time(strength: &Vec<i64>, k: i64) -> i64 {
    let n = strength.len();
    let full = 1usize << n;
    let mut best: Vec<i64> = vec![i64::MAX; full];
    best[0] = 0;
    for mask in 0..full {
        if best[mask] == i64::MAX {
            continue;
        }
        let x = 1 + mask.count_ones() as i64 * k;
        for i in 0..n {
            if mask & (1 << i) == 0 {
                let next = mask | (1 << i);
                let time = best[mask] + (strength[i] + x - 1) / x;
                if time < best[next] {
                    best[next] = time;
                }
            }
        }
    }
    best[full - 1]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn strength_draw(seed: &mut i64) -> i64 {
    // two draws a strength, since a draw is less than 32768
    let a = next_random(seed);
    let b = next_random(seed);
    1 + (a * 32768 + b) % 1000000
}

fn main() {
    // 8 locks, the constraints' most, strengths up to 10^6, drawn once;
    // then 20000 rounds, the r-th drawing one strength anew and answering
    // with k = 1 + r % 10
    let mut seed: i64 = 3376;
    let mut strength: Vec<i64> = (0..8).map(|_| strength_draw(&mut seed)).collect();
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..20000i64 {
        strength[(r % 8) as usize] = strength_draw(&mut seed);
        let got = find_minimum_time(&strength, 1 + r % 10);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    println!("20000 rounds over 8 locks: sum {}, checksum {}", total, check);
}
