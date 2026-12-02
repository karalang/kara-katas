// LeetCode #1898: Maximum Number of Removable Characters --
// the bench in Rust: the ★ arm over 100 calls on 20 strings of 10^5 random
// letters, each with a removal order of all but one place, built once,
// each call's case drawn from the checksum so far. Each call is handed the
// strings and the list themselves, not copies.

fn maximum_removals(s: &str, p: &str, removable: &[i64]) -> i64 {
    let s = s.as_bytes();
    let p = p.as_bytes();
    let m = removable.len() as i64;
    let mut turn = vec![m; s.len()];
    for (i, &r) in removable.iter().enumerate() {
        turn[r as usize] = i as i64;
    }
    let keeps = |k: i64| {
        let mut j = 0;
        for i in 0..s.len() {
            if j < p.len() && turn[i] >= k && s[i] == p[j] {
                j += 1;
            }
        }
        j == p.len()
    };
    let mut lo = 0;
    let mut hi = m;
    while lo < hi {
        let mid = (lo + hi + 1) / 2;
        if keeps(mid) {
            lo = mid;
        } else {
            hi = mid - 1;
        }
    }
    lo
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1898i64;
    let mut strings: Vec<String> = Vec::new();
    let mut subs: Vec<String> = Vec::new();
    let mut orders: Vec<Vec<i64>> = Vec::new();
    for _ in 0..20 {
        let mut s = String::new();
        for _ in 0..100000 {
            s.push((b'a' + (next_random(&mut seed) % 26) as u8) as char);
        }
        let p: String = s.bytes().step_by(50).map(|b| b as char).collect();
        let mut order: Vec<i64> = (0..100000).collect();
        for i in (1..100000usize).rev() {
            let j = (next_random(&mut seed) % (i as i64 + 1)) as usize;
            order.swap(i, j);
        }
        order.pop();
        strings.push(s);
        subs.push(p);
        orders.push(order);
    }
    let mut check: i64 = 0;
    for call in 0..100i64 {
        let c = ((check * 7 + call) % 20) as usize;
        check = (check * 31 + maximum_removals(&strings[c], &subs[c], &orders[c])) % 1000000007;
    }
    println!("100 calls: checksum {}", check);
}
