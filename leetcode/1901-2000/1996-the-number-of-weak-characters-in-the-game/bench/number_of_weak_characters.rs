// LeetCode #1996: The Number of Weak Characters in the Game -- bench, the
// ★ arm in Rust

fn number_of_weak_characters(properties: &[Vec<i64>]) -> i64 {
    let mut sorted = properties.to_vec();
    sorted.sort_by(|p, q| if p[0] != q[0] { q[0].cmp(&p[0]) } else { p[1].cmp(&q[1]) });
    let mut most = 0;
    let mut weak = 0;
    for p in sorted.iter() {
        if p[1] < most {
            weak += 1;
        }
        most = most.max(p[1]);
    }
    weak
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 1996;
    let mut lists: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..10 {
        let props: Vec<Vec<i64>> = (0..100000)
            .map(|_| {
                let a = 1 + next_random(&mut seed) % 100000;
                let d = 1 + next_random(&mut seed) % 100000;
                vec![a, d]
            })
            .collect();
        lists.push(props);
    }
    let mut check: i64 = 0;
    for _ in 0..40 {
        check = (check * 31 + number_of_weak_characters(&lists[(check % 10) as usize])) % 1000000007;
    }
    println!("40 calls: checksum {}", check);
}
