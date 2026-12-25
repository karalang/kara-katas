// Bench for LeetCode #3581: the star arm on
// 500000 values generated in the loop from
// the LCG (seed 3581, continuing across
// values): each n is 1 + (hi * 32768 + lo)
// % 1000000000 from two draws, covering
// 1..=10^9. Generation is inside the timed
// region for every implementation. The sink
// folds every answer as check = (check *
// 131 + got % 1000000007) % 1000000007 and
// prints "500000 values: checksum N".

const WORDS: [&str; 10] = [
    "zero", "one", "two", "three", "four",
    "five", "six", "seven", "eight", "nine",
];

fn count_odd_letters(n: i64) -> i64 {
    let mut mask: i64 = 0;
    let mut x = n;
    loop {
        for c in WORDS[(x % 10) as usize].chars() {
            mask ^= 1 << (c as i64 - 97);
        }
        x /= 10;
        if x == 0 {
            break;
        }
    }
    mask.count_ones() as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3581;
    let mut check: i64 = 0;
    for _i in 0..500000 {
        let hi = next_random(&mut seed);
        let lo = next_random(&mut seed);
        let n = 1 + (hi * 32768 + lo) % 1000000000;
        let got = count_odd_letters(n);
        check = (check * 131 + got % 1000000007) % 1000000007;
    }
    println!("500000 values: checksum {}", check);
}
