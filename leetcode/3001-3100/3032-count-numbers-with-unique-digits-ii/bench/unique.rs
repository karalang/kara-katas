// LeetCode #3032: Count Numbers With Unique Digits II -- the bench twin
// of unique.kara: every number from a to b taken apart digit by digit,
// each digit marked in a bit mask, and the number counted when no digit
// finds its bit already set.
fn number_count(a: i64, b: i64) -> i64 {
    let mut count = 0;
    for x in a..b + 1 {
        let mut seen = 0i64;
        let mut rest = x;
        let mut unique = true;
        while rest > 0 {
            let bit = 1i64 << (rest % 10);
            if seen & bit != 0 {
                unique = false;
                break;
            }
            seen |= bit;
            rest /= 10;
        }
        if unique {
            count += 1;
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (50000, 2i64);
    let mut seed = 3032;
    let mut cases: Vec<(i64, i64)> = Vec::new();
    for _ in 0..count {
        let x = 1 + next_random(&mut seed) % 1000;
        let y = 1 + next_random(&mut seed) % 1000;
        cases.push((x.min(y), x.max(y)));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for &(a, b) in cases.iter() {
            check = (check * 31 + number_count(a, b) + round) % 1000000007;
        }
    }
    println!("{} ranges within 1 to 1000, {} rounds: checksum {}", count, rounds, check);
}
