// LeetCode #2445 bench -- Rust: the star arm (parity to the
// root) on 200 random cases from the LCG: 1..100000 nodes and 1..100000 queries each.

fn count_from(v: i64, parity: i64, n: i64, flip: &[i64]) -> i64 {
    let here = parity ^ flip[v as usize];
    let mut total = here;
    if 2 * v <= n {
        total += count_from(2 * v, here, n, flip);
    }
    if 2 * v + 1 <= n {
        total += count_from(2 * v + 1, here, n, flip);
    }
    total
}

fn number_of_nodes(n: i64, queries: &[i64]) -> i64 {
    let mut flip = vec![0i64; (n + 1) as usize];
    for &q in queries {
        flip[q as usize] ^= 1;
    }
    count_from(1, 0, n, &flip)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2445;
    let mut check: i64 = 0;
    for _ in 0..200 {
        let n = 1 + next_random(&mut seed) % 100000;
        let qlen = 1 + next_random(&mut seed) % 100000;
        let mut queries: Vec<i64> = Vec::new();
        for _ in 0..qlen {
            queries.push(1 + next_random(&mut seed) % n);
        }
        let got = number_of_nodes(n, &queries);
        check = (check * 131 + got) % 1000000007;
    }
    println!("200 random cases: checksum {}", check);
}
