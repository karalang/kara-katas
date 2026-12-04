// LeetCode #1496: Path Crossing -- the bench in Rust, mirroring
// is_path_crossing.kara: every point the walk reaches kept in a set.
use std::collections::HashSet;

fn is_path_crossing(path: &str) -> bool {
    let mut seen: HashSet<(i32, i32)> = HashSet::new();
    let (mut x, mut y) = (0, 0);
    seen.insert((x, y));
    for step in path.chars() {
        match step {
            'N' => y += 1,
            'S' => y -= 1,
            'E' => x += 1,
            _ => x -= 1,
        }
        if !seen.insert((x, y)) {
            return true;
        }
    }
    false
}

fn main() {
    let mut seed: i64 = 1496;
    let mut steps: Vec<char> = Vec::new();
    for _ in 0..10000 {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        steps.push(if seed / 65536 % 2 == 0 { 'N' } else { 'E' });
    }
    let mut check: i64 = 0;
    for call in 0..1000i64 {
        let at = ((check + call * 7919) % 10000) as usize;
        let kept = steps[at];
        steps[at] = if call % 2 == 0 { 'S' } else { 'W' };
        let path: String = steps.iter().collect();
        check = (check * 31 + if is_path_crossing(&path) { 2 } else { 1 } + at as i64) % 1000000007;
        steps[at] = kept;
    }
    println!("1000 calls over 10000 steps: checksum {}", check);
}
