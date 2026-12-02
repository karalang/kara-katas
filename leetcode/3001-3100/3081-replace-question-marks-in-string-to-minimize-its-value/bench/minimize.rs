// LeetCode #3081 bench -- the ★ arm: each question mark takes the
// letter used least so far, the smallest on a tie; the chosen letters
// are sorted and written into the marks left to right.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn minimize_string_value(s: &str) -> String {
    let mut count = [0i64; 26];
    for c in s.chars() {
        if c != '?' {
            count[(c as u8 - b'a') as usize] += 1;
        }
    }
    let mut chosen: Vec<char> = Vec::new();
    for c in s.chars() {
        if c == '?' {
            let mut best = 0;
            for l in 1..26 {
                if count[l] < count[best] {
                    best = l;
                }
            }
            count[best] += 1;
            chosen.push((b'a' + best as u8) as char);
        }
    }
    chosen.sort();
    let mut next = 0;
    let mut out = String::new();
    for c in s.chars() {
        if c == '?' {
            out.push(chosen[next]);
            next += 1;
        } else {
            out.push(c);
        }
    }
    out
}

fn main() {
    let (count, size, rounds) = (20, 100000, 4);
    let letters: Vec<char> = "abcdefghijklmnopqrstuvwxyz".chars().collect();
    let mut seed = 3081;
    let mut cases: Vec<String> = Vec::new();
    for _ in 0..count {
        let mut s = String::new();
        for _ in 0..size {
            s.push(if next_random(&mut seed) % 2 == 0 { '?' } else { letters[(next_random(&mut seed) % 26) as usize] });
        }
        cases.push(s);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for s in cases.iter() {
            for b in minimize_string_value(s).bytes() {
                check = (check * 131 + b as i64) % 1000000007;
            }
            check = (check * 131 + 1 + round) % 1000000007;
        }
    }
    println!("{} strings of {} letters, {} rounds: checksum {}", count, size, rounds, check);
}
