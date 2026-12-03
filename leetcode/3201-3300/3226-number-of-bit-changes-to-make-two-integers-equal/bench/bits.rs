// LeetCode #3226 -- a change only clears a 1 bit of n, so k must sit
// inside n (n & k == k), and then every bit of n that k lacks is one
// change: the set bits of n ^ k. O(1)

fn min_changes(n: i64, k: i64) -> i64 {
    if n & k == k { (n ^ k).count_ones() as i64 } else { -1 }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3226;
    let mut pairs: Vec<(i64, i64)> = Vec::new();
    for _ in 0..100000 {
        let a = next_random(&mut seed);
        let n = 1 + (a * 32768 + next_random(&mut seed)) % 1000000;
        let a = next_random(&mut seed);
        let mut k = 1 + (a * 32768 + next_random(&mut seed)) % 1000000;
        if next_random(&mut seed) % 2 == 0 {
            k = (n & k).max(1);
        }
        pairs.push((n, k));
    }
    let mut total = 0;
    let mut check: i64 = 0;
    for _ in 0..200 {
        for &(n, k) in pairs.iter() {
            let c = min_changes(n, k);
            total += c;
            check = (check * 31 + c + 2) % 1000000007;
        }
    }
    println!("100000 pairs, 200 rounds: answer sum {total}, checksum {check}");
}
