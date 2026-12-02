// LeetCode #1963 bench: four strings of 10^6 brackets, half of each in a
// random order, drawn once; then 300 calls of the ★ arm, each on the string
// the checksum so far picks.

fn min_swaps(s: &str) -> i64 {
    // brackets matched greedily as they come; the closing ones left
    // unmatched, `m` of them, face `m` unmatched opening ones after them,
    // and one swap of the first such pair fixes two of each
    let mut open = 0i64;
    let mut unmatched = 0i64;
    for c in s.chars() {
        if c == '[' {
            open += 1;
        } else if open > 0 {
            open -= 1;
        } else {
            unmatched += 1;
        }
    }
    (unmatched + 1) / 2
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_brackets(seed: &mut i64, n: i64) -> String {
    let mut c: Vec<char> = (0..n).map(|i| if i < n / 2 { '[' } else { ']' }).collect();
    for i in (1..n).rev() {
        let j = next_random(seed) % (i + 1);
        c.swap(i as usize, j as usize);
    }
    c.iter().collect()
}

fn main() {
    let mut seed = 1963;
    let strings: Vec<String> = (0..4).map(|_| random_brackets(&mut seed, 1000000)).collect();
    let mut check: i64 = 0;
    for _ in 0..300 {
        let m = min_swaps(&strings[(check % 4) as usize]);
        check = (check * 31 + m) % 1000000007;
    }
    println!("300 calls: checksum {}", check);
}
