// LeetCode #3305 -- the bench, in Rust, the same as substrings.kara:
// every start, extended one letter at a time, with a count per vowel and
// of consonants; a substring counted when all five vowels are in and the
// consonants are exactly k, and the start given up once they pass k.

fn vowel_index(c: char) -> i64 {
    match c {
        'a' => 0,
        'e' => 1,
        'i' => 2,
        'o' => 3,
        'u' => 4,
        _ => -1,
    }
}

fn count_of_substrings(word: &str, k: i64) -> i64 {
    let letters: Vec<char> = word.chars().collect();
    let n = letters.len();
    let mut count = 0;
    for start in 0..n {
        let mut seen = [0i64; 5];
        let mut kinds = 0;
        let mut consonants = 0;
        for end in start..n {
            let v = vowel_index(letters[end]);
            if v < 0 {
                consonants += 1;
                if consonants > k {
                    break;
                }
            } else {
                if seen[v as usize] == 0 {
                    kinds += 1;
                }
                seen[v as usize] += 1;
            }
            if kinds == 5 && consonants == k {
                count += 1;
            }
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 4000 words of 250 letters, the constraints' most, over the vowels
    // and two consonants, each with k from 0 to 19, all drawn before any
    // is answered
    let mut seed = 3305i64;
    let letters: Vec<char> = "aeioubc".chars().collect();
    let mut cases: Vec<(String, i64)> = Vec::new();
    for _ in 0..4000 {
        let mut word = String::new();
        for _ in 0..250 {
            word.push(letters[(next_random(&mut seed) % 7) as usize]);
        }
        let k = next_random(&mut seed) % 20;
        cases.push((word, k));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for (word, k) in cases.iter() {
        let count = count_of_substrings(word, *k);
        total += count;
        check = (check * 31 + count + 1) % 1000000007;
    }
    println!("4000 words of 250 letters: count sum {}, checksum {}", total, check);
}
