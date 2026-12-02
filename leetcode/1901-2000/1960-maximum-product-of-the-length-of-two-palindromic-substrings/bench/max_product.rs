// LeetCode #1960 bench: ten strings of 10^5 letters built once, five
// from two letters and five from three, then 100 calls of the ★ arm, each
// on the string the checksum so far picks.

fn max_product(s: &str) -> i64 {
    // Manacher's scan gives `reach[c]`, the odd palindromes centred at `c`;
    // the longest ending and starting at each place spread from each
    // centre's longest, then the best on each side of each cut multiplied
    let b = s.as_bytes();
    let n = b.len() as i64;
    let mut reach: Vec<i64> = vec![0; n as usize];
    let mut lo: i64 = 0;
    let mut hi: i64 = -1;
    for i in 0..n {
        let mut k = if i > hi { 1 } else { reach[(lo + hi - i) as usize].min(hi - i + 1) };
        while i - k >= 0 && i + k < n && b[(i - k) as usize] == b[(i + k) as usize] {
            k += 1;
        }
        reach[i as usize] = k;
        if i + k - 1 > hi {
            lo = i - k + 1;
            hi = i + k - 1;
        }
    }
    let nu = n as usize;
    let mut ending: Vec<i64> = vec![1; nu];
    let mut starting: Vec<i64> = vec![1; nu];
    for c in 0..nu {
        let e = c + reach[c] as usize - 1;
        ending[e] = ending[e].max(2 * reach[c] - 1);
        let st = c + 1 - reach[c] as usize;
        starting[st] = starting[st].max(2 * reach[c] - 1);
    }
    for i in (0..nu - 1).rev() {
        ending[i] = ending[i].max(ending[i + 1] - 2);
    }
    for i in 1..nu {
        starting[i] = starting[i].max(starting[i - 1] - 2);
    }
    for i in 1..nu {
        ending[i] = ending[i].max(ending[i - 1]);
    }
    for i in (0..nu - 1).rev() {
        starting[i] = starting[i].max(starting[i + 1]);
    }
    let mut best = 0;
    for cut in 0..nu - 1 {
        best = best.max(ending[cut] * starting[cut + 1]);
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1960;
    let mut strings: Vec<String> = Vec::new();
    for k in 0..10 {
        let mut s = String::new();
        for _ in 0..100000 {
            s.push((b'a' + (next_random(&mut seed) % (2 + k % 2)) as u8) as char);
        }
        strings.push(s);
    }
    let mut check: i64 = 0;
    for _ in 0..100 {
        check = (check * 31 + max_product(&strings[(check % 10) as usize])) % 1000000007;
    }
    println!("100 calls: checksum {}", check);
}
