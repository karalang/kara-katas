// Mirror of chairs.kara's bench (the ★ arm).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn minimum_chairs(s: String) -> i64 {
    let mut inside = 0;
    let mut most = 0;
    for c in s.chars() {
        if c == 'E' {
            inside += 1;
            most = most.max(inside);
        } else {
            inside -= 1;
        }
    }
    most
}

fn main() {
    let mut seed: i64 = 3168;
    let mut strings: Vec<String> = Vec::new();
    for t in 0..200000 {
        let leave = t % 100;
        let mut s = String::new();
        let mut inside = 0;
        for _ in 0..50 {
            if inside > 0 && next_random(&mut seed) % 100 < leave {
                s.push('L');
                inside -= 1;
            } else {
                s.push('E');
                inside += 1;
            }
        }
        strings.push(s);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..4 {
        for s in strings.iter() {
            let chairs = minimum_chairs(s.clone());
            total += chairs;
            check = (check * 31 + chairs) % 1000000007;
        }
    }
    println!("200000 strings of 50 events, 4 rounds: {} chairs, checksum {}", total, check);
}
