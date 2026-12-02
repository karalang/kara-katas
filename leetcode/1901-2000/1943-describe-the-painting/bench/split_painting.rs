fn split_painting(segments: &[[i64; 3]]) -> Vec<[i64; 3]> {
    let mut top = 0;
    for s in segments {
        top = top.max(s[1]);
    }
    let mut delta = vec![0i64; top as usize + 1];
    let mut cut = vec![false; top as usize + 1];
    for s in segments {
        delta[s[0] as usize] += s[2];
        delta[s[1] as usize] -= s[2];
        cut[s[0] as usize] = true;
        cut[s[1] as usize] = true;
    }
    let mut painting = Vec::new();
    let mut sum = 0;
    let mut from = 0;
    for x in 0..=top {
        if !cut[x as usize] {
            continue;
        }
        if sum > 0 {
            painting.push([from, x, sum]);
        }
        sum += delta[x as usize];
        from = x;
    }
    painting
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn two(seed: &mut i64) -> i64 {
    let a = next_random(seed);
    let b = next_random(seed);
    a * 32768 + b
}

fn main() {
    let mut seed: i64 = 1943;
    let mut paintings: Vec<Vec<[i64; 3]>> = Vec::new();
    for _ in 0..10 {
        let mut segments = Vec::new();
        for i in 0..20000i64 {
            let start = 1 + two(&mut seed) % 95000;
            let end = start + 1 + two(&mut seed) % 5000;
            let color = i * 50000 + 1 + two(&mut seed) % 50000;
            segments.push([start, end, color]);
        }
        paintings.push(segments);
    }
    let mut check: i64 = 0;
    for _ in 0..200 {
        for p in split_painting(&paintings[(check % 10) as usize]) {
            check = (check * 31 + p[0] + p[1] + p[2]) % 1000000007;
        }
    }
    println!("200 calls: checksum {}", check);
}
