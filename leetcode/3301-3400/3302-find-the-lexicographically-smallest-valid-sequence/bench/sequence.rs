// LeetCode #3302 -- the bench, in Rust, the same as sequence.kara:
// reach[i] is the first index of word2 whose tail word1[i..] holds as a
// subsequence; walking word1, a matching letter is taken, and a
// different one is taken as the one change while the change is unused
// and the rest of word2 fits in what follows.

fn valid_sequence(word1: &str, word2: &str) -> Vec<i64> {
    let a = word1.as_bytes();
    let b = word2.as_bytes();
    let n = a.len();
    let m = b.len();
    let mut reach = vec![m; n + 1];
    let mut j = m;
    for i in (0..n).rev() {
        if j > 0 && a[i] == b[j - 1] {
            j -= 1;
        }
        reach[i] = j;
    }
    let mut picked: Vec<i64> = Vec::new();
    let mut changed = false;
    let mut j = 0;
    for i in 0..n {
        if j == m {
            break;
        }
        if a[i] == b[j] {
            picked.push(i as i64);
            j += 1;
        } else if !changed && reach[i + 1] <= j + 1 {
            picked.push(i as i64);
            changed = true;
            j += 1;
        }
    }
    if j == m { picked } else { Vec::new() }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn text_of(length: i64, letters: i64, seed: &mut i64) -> String {
    (0..length).map(|_| (97 + next_random(seed) % letters) as u8 as char).collect()
}

fn main() {
    // 30 cases of a word1 of 300000 letters, the constraints' most, over
    // three letters, and a word2 of 100000 drawn the same way, all drawn
    // before any is answered
    let mut seed = 3302i64;
    let mut cases: Vec<(String, String)> = Vec::new();
    for _ in 0..30 {
        let word1 = text_of(300000, 3, &mut seed);
        let word2 = text_of(100000, 3, &mut seed);
        cases.push((word1, word2));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for (word1, word2) in cases.iter() {
        let picked = valid_sequence(word1, word2);
        total += picked.len() as i64;
        for &i in picked.iter() {
            check = (check * 31 + i + 1) % 1000000007;
        }
    }
    println!("30 cases of 300000 and 100000 letters: length sum {}, checksum {}", total, check);
}
