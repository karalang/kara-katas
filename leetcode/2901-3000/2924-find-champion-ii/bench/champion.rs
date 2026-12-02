// LeetCode #2924: Find Champion II -- the bench's Rust mirror (see
// champion.kara).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn find_champion(n: usize, edges: &[Vec<i64>]) -> i64 {
    let mut indegree = vec![0i64; n];
    for e in edges {
        indegree[e[1] as usize] += 1;
    }
    let mut champion = -1;
    for team in 0..n {
        if indegree[team] == 0 {
            if champion >= 0 {
                return -1;
            }
            champion = team as i64;
        }
    }
    champion
}

fn main() {
    let (count, rounds, n) = (2000usize, 100i64, 100usize);
    let odds = [1i64, 3, 20, 200];
    let mut seed = 2924i64;
    let mut cases: Vec<Vec<Vec<i64>>> = Vec::new();
    for c in 0..count {
        let mut order: Vec<i64> = (0..n as i64).collect();
        for i in (1..n).rev() {
            let j = (next_random(&mut seed) % (i as i64 + 1)) as usize;
            order.swap(i, j);
        }
        let mut edges = Vec::new();
        for a in 0..n {
            for b in a + 1..n {
                if next_random(&mut seed) % odds[c % 4] == 0 {
                    edges.push(vec![order[a], order[b]]);
                }
            }
        }
        cases.push(edges);
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for edges in &cases {
            check = (check * 31 + find_champion(n, edges) + 1 + round) % 1000000007;
        }
    }
    println!("{count} DAGs of {n}, {rounds} rounds: checksum {check}");
}
