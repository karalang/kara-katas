// LeetCode #1987 bench: ten strings of 10^5 binary digits, a 1 with
// chance 1 to 7 in 8, drawn once; then 500 calls of the ★ arm, each on
// the string the checksum so far picks.

const MOD: i64 = 1000000007;

fn number_of_unique_good_subsequences(binary: &str) -> i64 {
    // the distinct good subsequences, those that start with a 1, counted
    // by their last digit: a 1 extends every one of them and starts the
    // lone "1", which makes all that end in 1 now, as each that ended in 1
    // before is one of those extended; a 0 does the same for those that
    // end in 0, and starts nothing. "0" itself is counted apart, once if
    // any 0 is in the string
    let mut ends0 = 0;
    let mut ends1 = 0;
    let mut has_zero = 0;
    for b in binary.bytes() {
        if b == b'1' {
            ends1 = (ends0 + ends1 + 1) % MOD;
        } else {
            ends0 = (ends0 + ends1) % MOD;
            has_zero = 1;
        }
    }
    (ends0 + ends1 + has_zero) % MOD
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1987;
    let mut strings: Vec<String> = Vec::new();
    for _ in 0..10 {
        let ones = 1 + next_random(&mut seed) % 7;
        let mut s = String::new();
        for _ in 0..100000 {
            s.push_str(if next_random(&mut seed) % 8 < ones { "1" } else { "0" });
        }
        strings.push(s);
    }
    let mut check: i64 = 0;
    for _ in 0..500 {
        check = (check * 31 + number_of_unique_good_subsequences(&strings[(check % 10) as usize])) % 1000000007;
    }
    println!("500 calls: checksum {}", check);
}
