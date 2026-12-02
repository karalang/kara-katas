// LeetCode #2565 bench, Rust: the ★ arm (greedy matches of t from the
// front and the back of s, then one pointer following another) over 600
// pairs of 3000 and 2000 letters, 10 passes.

fn minimum_score(s: &str, t: &str) -> i64 {
    let (a, b) = (s.as_bytes(), t.as_bytes());
    let (n, m) = (a.len() as i64, b.len());
    let mut left = vec![n + 1; m + 1];
    left[0] = 0;
    let mut p = 0i64;
    for k in 0..m {
        while p < n && a[p as usize] != b[k] {
            p += 1;
        }
        if p == n {
            break;
        }
        p += 1;
        left[k + 1] = p;
    }
    let mut right = vec![-1i64; m + 1];
    right[m] = n;
    let mut q = n;
    for k in (0..m).rev() {
        while q > 0 && a[(q - 1) as usize] != b[k] {
            q -= 1;
        }
        if q == 0 {
            break;
        }
        q -= 1;
        right[k] = q;
    }
    let mut best = m;
    let mut j = 0;
    for i in 0..=m {
        if left[i] > n {
            break;
        }
        j = j.max(i);
        while right[j] < left[i] {
            j += 1;
        }
        best = best.min(j - i);
    }
    best as i64
}

struct Rng(i64);

impl Rng {
    fn next_random(&mut self) -> i64 {
        self.0 = (self.0 * 1103515245 + 12345) % 2147483648;
        self.0 / 65536
    }

    fn word(&mut self, len: usize) -> Vec<u8> {
        (0..len).map(|_| b"abc"[(self.next_random() % 3) as usize]).collect()
    }
}

fn next_letter(c: u8) -> u8 {
    match c {
        b'a' => b'b',
        b'b' => b'c',
        _ => b'a',
    }
}

fn main() {
    let mut rng = Rng(2565);
    let mut pairs: Vec<(Vec<u8>, Vec<u8>)> = Vec::new();
    for _ in 0..600 {
        let s = rng.word(3000);
        let t = rng.word(2000);
        pairs.push((s, t));
    }
    let n = pairs.len() as i64;
    let mut check: i64 = 0;
    for pass in 0..10 {
        for (s, t) in pairs.iter_mut() {
            let i = (rng.next_random() % 3000) as usize;
            s[i] = next_letter(s[i]);
            let j = (rng.next_random() % 2000) as usize;
            t[j] = next_letter(t[j]);
        }
        let start = check % n;
        for i in 0..n {
            let (s, t) = &pairs[((start + i) % n) as usize];
            let s = String::from_utf8(s.clone()).unwrap();
            let t = String::from_utf8(t.clone()).unwrap();
            let v = minimum_score(&s, &t);
            check = (check * 31 + v + pass) % 1000000007;
        }
    }
    println!("10 passes over 600 pairs of 3000 and 2000 letters: checksum {check}");
}
