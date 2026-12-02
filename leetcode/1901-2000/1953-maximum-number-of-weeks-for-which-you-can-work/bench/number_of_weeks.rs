// LeetCode #1953 bench: ten lists of 10^5 projects built once, five of
// random sizes up to 10^9 and five of sizes up to 100 with one of 10^9
// among them, then 1000 calls of the ★ arm, each on the list the checksum
// so far picks.

fn number_of_weeks(milestones: &[i64]) -> i64 {
    // only the largest project can strand milestones
    let mut total = 0;
    let mut largest = 0;
    for &m in milestones {
        total += m;
        largest = largest.max(m);
    }
    let rest = total - largest;
    if largest <= rest + 1 { total } else { 2 * rest + 1 }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1953;
    let mut lists: Vec<Vec<i64>> = Vec::new();
    for k in 0..10 {
        let top = if k % 2 == 0 { 1000000000 } else { 100 };
        let mut m: Vec<i64> = (0..100000).map(|_| {
            let a = next_random(&mut seed);
            let b = next_random(&mut seed);
            1 + (a * 32768 + b) % top
        }).collect();
        if k % 2 == 1 {
            m[k * 1000] = 1000000000;
        }
        lists.push(m);
    }
    let mut check: i64 = 0;
    for _ in 0..1000 {
        check = (check * 31 + number_of_weeks(&lists[(check % 10) as usize])) % 1000000007;
    }
    println!("1000 calls: checksum {}", check);
}
