// LeetCode #2612: Minimum Reverse Operations -- in Rust, benched with the
// jump pointer arm, the same algorithm as reverse.kara, and the same
// workload.

use std::collections::VecDeque;

fn find(next: &mut [i64], i: i64) -> i64 {
    let mut root = i;
    while next[root as usize] != root {
        root = next[root as usize];
    }
    let mut at = i;
    while next[at as usize] != root {
        let after = next[at as usize];
        next[at as usize] = root;
        at = after;
    }
    root
}

fn min_reverse_operations(n: i64, p: i64, banned: &[i64], k: i64) -> Vec<i64> {
    let mut steps = vec![-1i64; n as usize];
    let mut next: Vec<i64> = (0..n + 2).collect();
    for &b in banned.iter().chain(std::iter::once(&p)) {
        next[b as usize] = b + 2;
    }
    steps[p as usize] = 0;
    let mut queue: VecDeque<i64> = VecDeque::new();
    queue.push_back(p);
    while let Some(pos) = queue.pop_front() {
        let low = 2 * (pos - k + 1).max(0) + k - 1 - pos;
        let high = 2 * pos.min(n - k) + k - 1 - pos;
        let mut j = find(&mut next, low);
        while j <= high {
            steps[j as usize] = steps[pos as usize] + 1;
            queue.push_back(j);
            next[j as usize] = j + 2;
            j = find(&mut next, j);
        }
    }
    steps
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn wide(seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    hi * 32768 + next_random(seed)
}

fn main() {
    let n: i64 = 100000;
    let mut seed: i64 = 2612;
    let mut is_banned: Vec<bool> = (0..n).map(|_| next_random(&mut seed) % 8 == 0).collect();
    let mut check: i64 = 0;
    for pass in 0..40 {
        for _ in 0..10 {
            let i = (wide(&mut seed) % n) as usize;
            is_banned[i] = !is_banned[i];
        }
        let p = wide(&mut seed) % n;
        is_banned[p as usize] = false;
        let k = wide(&mut seed) % n + 1;
        let banned: Vec<i64> = (0..n).filter(|&i| is_banned[i as usize]).collect();
        let total: i64 = min_reverse_operations(n, p, &banned, k).iter().map(|s| s + 1).sum();
        check = (check * 31 + total % 1000000007 + pass) % 1000000007;
    }
    println!("40 passes over 100000 places: checksum {}", check);
}
