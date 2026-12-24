// LeetCode #3458 bench -- Rust: the star arm (candidate
// intervals from each letter's first occurrence, expanded
// to cover the last occurrence of every letter met, then
// greedy by right end) on 2000 random block strings from
// the LCG: 4..8 blocks, each 800..1400 copies of one letter
// drawn from a..f, k in 1..4 -- repeated block letters are
// what make some blocks special and others not. The
// checksum folds in each answer.

fn max_substring_length(s: &str, k: i64) -> bool {
    let b = s.as_bytes();
    let n = b.len() as i64;
    let mut first = [n; 26];
    let mut last = [-1i64; 26];
    for (i, &ch) in b.iter().enumerate() {
        let c = (ch - b'a') as usize;
        if (i as i64) < first[c] {
            first[c] = i as i64;
        }
        last[c] = i as i64;
    }
    let mut candidates: Vec<(i64, i64)> = Vec::new();
    for c in 0..26 {
        if last[c] < 0 {
            continue;
        }
        let i = first[c];
        let mut r = last[c];
        let mut j = i;
        let mut ok = true;
        while j <= r {
            let d = (b[j as usize] - b'a') as usize;
            if first[d] < i {
                ok = false;
                break;
            }
            if last[d] > r {
                r = last[d];
            }
            j += 1;
        }
        if ok && !(i == 0 && r == n - 1) {
            candidates.push((r, i));
        }
    }
    candidates.sort();
    let mut count: i64 = 0;
    let mut prev_end: i64 = -1;
    for (r, i) in candidates {
        if i > prev_end {
            count += 1;
            prev_end = r;
        }
    }
    count >= k
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3458;
    let mut check: i64 = 0;
    for _ in 0..2000 {
        let blocks = 4 + next_random(&mut seed) % 5;
        let k = 1 + next_random(&mut seed) % 4;
        let mut bytes: Vec<u8> = Vec::new();
        for _b in 0..blocks {
            let letter = (next_random(&mut seed) % 6) as u8;
            let len = (800 + next_random(&mut seed) % 601) as usize;
            bytes.extend(std::iter::repeat(b'a' + letter).take(len));
        }
        let s = String::from_utf8(bytes).unwrap();
        check = (check * 131 + if max_substring_length(&s, k) { 1 } else { 0 }) % 1000000007;
    }
    println!("2000 random cases: checksum {}", check);
}
