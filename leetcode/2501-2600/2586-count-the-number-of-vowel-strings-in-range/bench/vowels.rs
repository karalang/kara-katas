// LeetCode #2586: Count the Number of Vowel Strings in Range -- the ★ arm
// in Rust, benched: the same end test and the same workload as
// vowels.kara.

fn is_vowel(c: char) -> bool {
    matches!(c, 'a' | 'e' | 'i' | 'o' | 'u')
}

fn vowel_strings(words: &[String], left: i64, right: i64) -> i64 {
    let mut count = 0;
    for i in left..right + 1 {
        let word = &words[i as usize];
        let first = word.chars().next().unwrap();
        let last = word.chars().last().unwrap();
        if is_vowel(first) && is_vowel(last) {
            count += 1;
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn wide(seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    hi * 32768 + next_random(seed)
}

fn random_word(len: i64, seed: &mut i64) -> String {
    let vowels: Vec<char> = "aeiou".chars().collect();
    let letters: Vec<char> = "abcdefghijklmnopqrstuvwxyz".chars().collect();
    let mut word = String::new();
    for _ in 0..len {
        if next_random(seed) % 2 == 0 {
            word.push(vowels[(next_random(seed) % 5) as usize]);
        } else {
            word.push(letters[(next_random(seed) % 26) as usize]);
        }
    }
    word
}

fn main() {
    let mut seed = 2586;
    let mut lists: Vec<Vec<String>> = Vec::new();
    for _ in 0..4 {
        lists.push((0..100000).map(|_| {
            let len = next_random(&mut seed) % 10 + 1;
            random_word(len, &mut seed)
        }).collect());
    }
    let count = lists.len();
    let mut check: i64 = 0;
    for pass in 0..50i64 {
        for l in 0..count {
            let at = (wide(&mut seed) % 100000) as usize;
            let len = next_random(&mut seed) % 10 + 1;
            lists[l][at] = random_word(len, &mut seed);
        }
        let start = (check % count as i64) as usize;
        for i in 0..count {
            let a = wide(&mut seed) % 100000;
            let b = wide(&mut seed) % 100000;
            check = (check * 31 + vowel_strings(&lists[(start + i) % count], a.min(b), a.max(b)) + pass) % 1000000007;
        }
    }
    println!("50 passes over 4 lists of 100000 words: checksum {}", check);
}
