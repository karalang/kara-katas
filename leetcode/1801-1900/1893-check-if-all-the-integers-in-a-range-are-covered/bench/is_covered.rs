// LeetCode #1893: Check if All the Integers in a Range Are Covered -- the bench
// in Rust: the same ★ algorithm and workload as is_covered.kara.

fn is_covered(ranges: &[Vec<i64>], left: i64, right: i64) -> bool {
    let mut diff = vec![0i64; 52];
    for r in ranges {
        diff[r[0] as usize] += 1;
        diff[(r[1] + 1) as usize] -= 1;
    }
    let mut held = 0;
    for x in 1..51i64 {
        held += diff[x as usize];
        if x >= left && x <= right && held == 0 {
            return false;
        }
    }
    true
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1893i64;
    let mut cases: Vec<(Vec<Vec<i64>>, i64, i64)> = Vec::new();
    for _ in 0..1000 {
        let ranges: Vec<Vec<i64>> = (0..50)
            .map(|_| {
                let a = 1 + next_random(&mut seed) % 50;
                let b = (a + next_random(&mut seed) % 4).min(50);
                vec![a, b]
            })
            .collect();
        let a = 1 + next_random(&mut seed) % 50;
        let b = (a + next_random(&mut seed) % 8).min(50);
        cases.push((ranges, a, b));
    }
    let mut check: i64 = 0;
    for call in 0..1000000i64 {
        let (ranges, left, right) = &cases[((check * 7 + call) % 1000) as usize];
        check = (check * 31 + if is_covered(ranges, *left, *right) { 2 } else { 1 }) % 1000000007;
    }
    println!("1000000 calls: checksum {}", check);
}
