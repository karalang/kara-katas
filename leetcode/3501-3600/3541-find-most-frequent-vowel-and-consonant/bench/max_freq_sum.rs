// LeetCode #3541 bench -- Rust: the star
// arm (one pass into a 26-slot count array,
// then the two class maxima) on 100000
// strings of length 100 generated in the
// loop from the LCG (seed 3541): each
// character advances seed = (seed *
// 1103515245 + 12345) % 2147483648 and
// takes the letter (seed / 65536) % 26.
// Generation is inside the timed region.
// The checksum folds in every answer as
// check = (check * 131 + got) % 1000000007.

fn max_freq_sum(s: &str) -> i64 {
    let mut counts = [0i64; 26];
    for b in s.bytes() {
        counts[(b - b'a') as usize] += 1;
    }
    let mut vowel: i64 = 0;
    let mut consonant: i64 = 0;
    for i in 0..26 {
        if i == 0 || i == 4 || i == 8 || i == 14 || i == 20 {
            if counts[i] > vowel {
                vowel = counts[i];
            }
        } else if counts[i] > consonant {
            consonant = counts[i];
        }
    }
    vowel + consonant
}

fn main() {
    let mut seed: i64 = 3541;
    let mut check: i64 = 0;
    for _ in 0..100000 {
        let mut s = String::with_capacity(100);
        for _ in 0..100 {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            let pick = ((seed / 65536) % 26) as u8;
            s.push((b'a' + pick) as char);
        }
        check = (check * 131 + max_freq_sum(&s)) % 1000000007;
    }
    println!("100000 strings: checksum {}", check);
}
