// LeetCode #3306 -- the bench, in Rust, the same as substrings.kara:
// exactly k consonants as at least k minus at least k + 1, each a
// sliding window whose left edge moves on while it holds every vowel and
// enough consonants, the edge then being the count for that right end.

fn vowel_index(c: u8) -> i64 {
    match c {
        b'a' => 0,
        b'e' => 1,
        b'i' => 2,
        b'o' => 3,
        b'u' => 4,
        _ => -1,
    }
}

fn at_least(letters: &[u8], bound: i64) -> i64 {
    let mut seen = [0i64; 5];
    let mut kinds = 0;
    let mut consonants = 0;
    let mut left = 0usize;
    let mut count = 0i64;
    for &c in letters.iter() {
        let v = vowel_index(c);
        if v < 0 {
            consonants += 1;
        } else {
            if seen[v as usize] == 0 {
                kinds += 1;
            }
            seen[v as usize] += 1;
        }
        while kinds == 5 && consonants >= bound {
            let w = vowel_index(letters[left]);
            if w < 0 {
                consonants -= 1;
            } else {
                seen[w as usize] -= 1;
                if seen[w as usize] == 0 {
                    kinds -= 1;
                }
            }
            left += 1;
        }
        count += left as i64;
    }
    count
}

fn count_of_substrings(word: &str, k: i64) -> i64 {
    at_least(word.as_bytes(), k) - at_least(word.as_bytes(), k + 1)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 30 words of 200000 letters, the constraints' most, over the vowels
    // and two consonants, each with k from 0 to 99, all drawn before any
    // is answered
    let mut seed = 3306i64;
    let letters: Vec<char> = "aeioubc".chars().collect();
    let mut cases: Vec<(String, i64)> = Vec::new();
    for _ in 0..30 {
        let mut word = String::new();
        for _ in 0..200000 {
            word.push(letters[(next_random(&mut seed) % 7) as usize]);
        }
        let k = next_random(&mut seed) % 100;
        cases.push((word, k));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for (word, k) in cases.iter() {
        let count = count_of_substrings(word, *k);
        total += count;
        check = (check * 31 + count + 1) % 1000000007;
    }
    println!("30 words of 200000 letters: count sum {}, checksum {}", total, check);
}
