// LeetCode #2559 bench -- Rust: the star arm (prefix
// sums of vowel-ended words, O(1) per query) on 20
// random cases from the LCG: 1..32768 words of 1..10
// letters each (every other letter drawn as a vowel)
// and as many queries as words, so building the words
// and the prefix array is the work.

fn is_vowel(c: char) -> bool {
    matches!(c, 'a' | 'e' | 'i' | 'o' | 'u')
}

fn vowel_strings(words: &[String], queries: &[[i64; 2]]) -> Vec<i64> {
    let mut prefix: Vec<i64> = vec![0];
    for word in words {
        let good = if word.chars().next().is_some_and(is_vowel)
            && word.chars().last().is_some_and(is_vowel)
        {
            1
        } else {
            0
        };
        prefix.push(prefix[prefix.len() - 1] + good);
    }
    let mut ans: Vec<i64> = Vec::new();
    for q in queries {
        ans.push(prefix[(q[1] + 1) as usize] - prefix[q[0] as usize]);
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_word(len: i64, seed: &mut i64) -> String {
    let vowels = b"aeiou";
    let letters = b"abcdefghijklmnopqrstuvwxyz";
    let mut word = String::new();
    for _ in 0..len {
        if next_random(seed) % 2 == 0 {
            word.push(vowels[(next_random(seed) % 5) as usize] as char);
        } else {
            word.push(letters[(next_random(seed) % 26) as usize] as char);
        }
    }
    word
}

fn main() {
    let mut seed: i64 = 2559;
    let mut check: i64 = 0;
    for _ in 0..20 {
        let n = 1 + next_random(&mut seed) % 32768;
        let mut words: Vec<String> = Vec::new();
        for _ in 0..n {
            let len = 1 + next_random(&mut seed) % 10;
            words.push(random_word(len, &mut seed));
        }
        let mut queries: Vec<[i64; 2]> = Vec::new();
        for _ in 0..n {
            let a = next_random(&mut seed) % n;
            let b = next_random(&mut seed) % n;
            queries.push([a.min(b), a.max(b)]);
        }
        for v in vowel_strings(&words, &queries) {
            check = (check * 131 + v) % 1000000007;
        }
    }
    println!("20 random cases: checksum {}", check);
}
