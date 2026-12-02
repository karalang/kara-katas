// LeetCode #1916: Count Ways to Build Rooms in an Ant Colony --
// the bench in Rust: the ★ arm over 200 calls, as ways_to_build_rooms.kara.

const MOD: i64 = 1000000007;

fn power(base: i64, exp: i64) -> i64 {
    let mut result = 1;
    let mut b = base % MOD;
    let mut e = exp;
    while e > 0 {
        if e % 2 == 1 {
            result = result * b % MOD;
        }
        b = b * b % MOD;
        e /= 2;
    }
    result
}

fn ways_to_build_rooms(prev_room: &[i64]) -> i64 {
    let n = prev_room.len();
    let mut size = vec![1i64; n];
    let mut order: Vec<usize> = vec![0];
    let mut children: Vec<Vec<usize>> = vec![Vec::new(); n];
    for v in 1..n {
        children[prev_room[v] as usize].push(v);
    }
    let mut at = 0;
    while at < order.len() {
        let v = order[at];
        at += 1;
        for &c in children[v].iter() {
            order.push(c);
        }
    }
    for &v in order.iter().rev() {
        if v != 0 {
            size[prev_room[v] as usize] += size[v];
        }
    }
    let mut product = 1;
    let mut factorial = 1;
    for v in 0..n {
        product = product * size[v] % MOD;
        factorial = factorial * (v as i64 + 1) % MOD;
    }
    factorial * power(product, MOD - 2) % MOD
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn tree_of(seed: &mut i64, n: usize) -> Vec<i64> {
    let mut order: Vec<i64> = (0..n as i64).collect();
    for i in (2..n).rev() {
        let j = 1 + (next_random(seed) % i as i64) as usize;
        order.swap(i, j);
    }
    let mut prev = vec![-1i64; n];
    for i in 1..n {
        prev[order[i] as usize] = order[(next_random(seed) % i as i64) as usize];
    }
    prev
}

fn main() {
    let mut seed = 1916;
    let trees: Vec<Vec<i64>> = (0..20).map(|_| tree_of(&mut seed, 100000)).collect();
    let mut check: i64 = 0;
    for i in 0..200i64 {
        let ways = ways_to_build_rooms(&trees[((check + i) % 20) as usize]);
        check = (check * 31 + ways) % 1000000007;
    }
    println!("200 calls: checksum {}", check);
}
