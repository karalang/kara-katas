// LeetCode #3228 -- to take the most operations, move the leftmost
// movable 1 first, so every 1 stops at each block of 0s on its way to
// the end: a 1 costs one operation per block of 0s to its right. Read
// left to right, each block of 0s that starts just after a 1 is crossed
// by every 1 seen so far. O(n)

fn max_operations(s: &String) -> i64 {
    let mut ones = 0;
    let mut total = 0;
    let mut previous = '0';
    for c in s.chars() {
        if c == '1' {
            ones += 1;
        } else if previous == '1' {
            total += ones;
        }
        previous = c;
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3228;
    let mut strings: Vec<String> = Vec::new();
    for _ in 0..20 {
        let one_in = 2 + next_random(&mut seed) % 5;
        let mut s = String::new();
        for _ in 0..100000 {
            s.push(if next_random(&mut seed) % one_in == 0 { '1' } else { '0' });
        }
        strings.push(s);
    }
    let mut total = 0;
    let mut check: i64 = 0;
    for _ in 0..40 {
        for s in strings.iter() {
            let moves = max_operations(s);
            total += moves;
            check = (check * 31 + moves) % 1000000007;
        }
    }
    println!("20 strings of 100000 digits, 40 rounds: operation sum {total}, checksum {check}");
}
