// LeetCode #2937 bench -- mirror of ops.kara: the longest common prefix
// walked letter by letter.
fn find_minimum_operations(s1: &str, s2: &str, s3: &str) -> i64 {
    let a = s1.as_bytes();
    let b = s2.as_bytes();
    let c = s3.as_bytes();
    let shortest = a.len().min(b.len()).min(c.len());
    let mut common = 0;
    while common < shortest && a[common] == b[common] && b[common] == c[common] {
        common += 1;
    }
    if common == 0 {
        -1
    } else {
        (a.len() + b.len() + c.len() - 3 * common) as i64
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_letters(seed: &mut i64, n: i64) -> String {
    (0..n).map(|_| if next_random(seed) % 2 == 0 { 'a' } else { 'b' }).collect()
}

fn main() {
    let count = 20000;
    let rounds = 100;
    let mut seed = 2937;
    let mut cases: Vec<Vec<String>> = Vec::new();
    for _ in 0..count {
        let lengths: Vec<i64> = (0..3).map(|_| 1 + next_random(&mut seed) % 100).collect();
        let shortest = *lengths.iter().min().unwrap();
        let shared = (shortest - next_random(&mut seed) % 3).max(0);
        let prefix = random_letters(&mut seed, shared);
        let triple: Vec<String> = lengths
            .iter()
            .map(|&n| prefix.clone() + &random_letters(&mut seed, n - shared))
            .collect();
        cases.push(triple);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for s in cases.iter() {
            check = (check * 31 + find_minimum_operations(&s[0], &s[1], &s[2]) + 1 + round) % 1000000007;
        }
    }
    println!("{} triples, {} rounds: checksum {}", count, rounds, check);
}
