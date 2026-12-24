// LeetCode #3543 bench -- Rust: the star
// arm (boolean (node, sum) DP iterated
// exactly k steps) on 80 DAGs generated
// in the loop from the LCG (seed 3543).
// Each case has n = 100: a backbone chain
// i -> i + 1 whose weights 1..=10 are
// drawn first (so 20-edge walks certainly
// exist), then for each pair j >= i + 2
// one draw, an edge i -> j when the draw
// is 0 mod 24, weight from the next draw
// -- about 300 edges, no duplicates, DAG
// by label order. The arm is asked
// k = 20, t = 600; generation is inside
// the timed region. The checksum folds in
// every answer as check = (check * 131 +
// got + 1) % 1000000007.

fn max_weight(n: i64, edges: &Vec<[i64; 3]>,
              k: i64, t: i64) -> i64 {
    if k == 0 {
        return 0;
    }
    let width = t.min(10 * k + 1);
    let mut cur =
        vec![false; (n * width) as usize];
    for node in 0..n {
        cur[(node * width) as usize] = true;
    }
    for _step in 0..k {
        let mut next =
            vec![false; (n * width) as usize];
        for e in edges.iter() {
            let (u, v, w) = (e[0], e[1], e[2]);
            for s in 0..width - w {
                if cur[(u * width + s) as usize] {
                    next[(v * width + s + w)
                        as usize] = true;
                }
            }
        }
        cur = next;
    }
    let mut s = width - 1;
    while s >= 0 {
        for node in 0..n {
            if cur[(node * width + s) as usize] {
                return s;
            }
        }
        s -= 1;
    }
    -1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let n: i64 = 100;
    let mut seed: i64 = 3543;
    let mut check: i64 = 0;
    for _case in 0..80 {
        let mut edges: Vec<[i64; 3]> = Vec::new();
        for i in 0..n - 1 {
            let w = 1 + next_random(&mut seed) % 10;
            edges.push([i, i + 1, w]);
        }
        for i in 0..n {
            for j in i + 2..n {
                if next_random(&mut seed) % 24 == 0 {
                    let w =
                        1 + next_random(&mut seed) % 10;
                    edges.push([i, j, w]);
                }
            }
        }
        let got = max_weight(n, &edges, 20, 600);
        check = (check * 131 + got + 1) % 1000000007;
    }
    println!("80 cases: checksum {}", check);
}
