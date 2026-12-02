// Mirror of stars.kara's bench (the ★ arm).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn clear_stars(s: String) -> String {
    let chars: Vec<char> = s.chars().collect();
    let mut stacks: Vec<Vec<usize>> = vec![Vec::new(); 26];
    let mut gone = vec![false; chars.len()];
    for (i, &c) in chars.iter().enumerate() {
        if c == '*' {
            gone[i] = true;
            for letter in 0..26 {
                if let Some(at) = stacks[letter].pop() {
                    gone[at] = true;
                    break;
                }
            }
        } else {
            stacks[c as usize - 97].push(i);
        }
    }
    chars.iter().enumerate().filter(|&(i, _)| !gone[i]).map(|(_, &c)| c).collect()
}

fn main() {
    let mut seed: i64 = 3170;
    let mut strings: Vec<String> = Vec::new();
    for t in 0..24 {
        let letters = 1 + (t * 5) % 26;
        let stars = 2 * t;
        let mut s = String::new();
        let mut open = 0;
        for _ in 0..100000 {
            if open > 0 && next_random(&mut seed) % 100 < stars {
                s.push('*');
                open -= 1;
            } else {
                s.push((b'a' + (next_random(&mut seed) % letters) as u8) as char);
                open += 1;
            }
        }
        strings.push(s);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..8 {
        for s in strings.iter() {
            let left = clear_stars(s.clone());
            total += left.len() as i64;
            for &b in left.as_bytes() {
                check = (check * 31 + b as i64) % 1000000007;
            }
        }
    }
    println!("24 strings of 100000 characters, 8 rounds: {} characters left, checksum {}", total, check);
}
