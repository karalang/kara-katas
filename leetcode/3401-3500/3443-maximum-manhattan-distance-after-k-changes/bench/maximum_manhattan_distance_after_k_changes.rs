// LeetCode #3443 bench -- Rust: the star arm
// (prefix counts, dist + 2 * min(k, minorities)
// per prefix) on 500 random walks from the LCG:
// 8000..12000 steps over N/S/E/W and k in 0..n.
// The checksum folds in each case's answer.
// Generation is inside the timed region.

fn maximum_manhattan_distance_after_k_changes(s: &str, k: i64) -> i64 {
    let mut north: i64 = 0;
    let mut south: i64 = 0;
    let mut east: i64 = 0;
    let mut west: i64 = 0;
    let mut best: i64 = 0;
    for b in s.bytes() {
        match b {
            b'N' => north += 1,
            b'S' => south += 1,
            b'E' => east += 1,
            _ => west += 1,
        }
        let dist = (north - south).abs() + (east - west).abs();
        let minorities = north.min(south) + east.min(west);
        let candidate = dist + 2 * k.min(minorities);
        if candidate > best {
            best = candidate;
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let dirs = [b'N', b'S', b'E', b'W'];
    let mut seed: i64 = 3443;
    let mut check: i64 = 0;
    for _case in 0..500 {
        let n = 8000 + next_random(&mut seed) % 4001;
        let k = next_random(&mut seed) % (n + 1);
        let mut out: Vec<u8> = Vec::new();
        for _i in 0..n {
            out.push(dirs[(next_random(&mut seed) % 4) as usize]);
        }
        let s = String::from_utf8(out).unwrap();
        check = (check * 131 + maximum_manhattan_distance_after_k_changes(&s, k)) % 1000000007;
    }
    println!("500 queries: checksum {}", check);
}
