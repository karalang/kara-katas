// LeetCode #3008: Find Beautiful Indices in the Given Array II -- the
// bench twin of indices.kara: the places where a and b start by
// Knuth-Morris-Pratt, then one pointer into b's places walked forward
// with the a places.

fn kmp_starts(s: &[u8], p: &[u8]) -> Vec<i64> {
    let m = p.len();
    let mut fail = vec![0usize; m];
    let mut q = 0usize;
    for i in 1..m {
        while q > 0 && p[i] != p[q] {
            q = fail[q - 1];
        }
        if p[i] == p[q] {
            q += 1;
        }
        fail[i] = q;
    }
    let mut found = Vec::new();
    q = 0;
    for i in 0..s.len() {
        while q > 0 && s[i] != p[q] {
            q = fail[q - 1];
        }
        if s[i] == p[q] {
            q += 1;
        }
        if q == m {
            found.push((i + 1 - m) as i64);
            q = fail[q - 1];
        }
    }
    found
}

fn beautiful_indices(s: &str, a: &str, b: &str, k: i64) -> Vec<i64> {
    let text = s.as_bytes().to_vec();
    let at_a = kmp_starts(&text, &a.as_bytes().to_vec());
    let at_b = kmp_starts(&text, &b.as_bytes().to_vec());
    let mut answer = Vec::new();
    let mut j = 0;
    for &i in &at_a {
        while j < at_b.len() && at_b[j] < i - k {
            j += 1;
        }
        if j < at_b.len() && at_b[j] <= i + k {
            answer.push(i);
        }
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n, rounds) = (10i64, 500000i64, 12i64);
    let mut seed = 3008;
    let mut cases: Vec<(String, String, String, i64)> = Vec::new();
    for _ in 0..count {
        let letters = 2 + next_random(&mut seed) % 2;
        let s: String = (0..n).map(|_| (b'a' + (next_random(&mut seed) % letters) as u8) as char).collect();
        let la = 1 + next_random(&mut seed) % 20;
        let at = next_random(&mut seed) % (n - la);
        let a = s[at as usize..(at + la) as usize].to_string();
        let lb = 1 + next_random(&mut seed) % 20;
        let bt = next_random(&mut seed) % (n - lb);
        let b = s[bt as usize..(bt + lb) as usize].to_string();
        let k = 1 + next_random(&mut seed) % 100000;
        cases.push((s, a, b, k));
    }
    let mut check = 0;
    for round in 0..rounds {
        for (s, a, b, k) in &cases {
            let found = beautiful_indices(s, a, b, *k);
            let last = if found.is_empty() { -1 } else { found[found.len() - 1] };
            check = (check * 31 + found.len() as i64 + last + round) % 1000000007;
        }
    }
    println!("{} strings of {} letters, {} rounds: checksum {}", count, n, rounds, check);
}
