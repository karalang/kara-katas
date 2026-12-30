// Bench for LeetCode #3650: the star
// arm on 120 cases generated in the
// loop. Each case has n = 1000 nodes
// and m = 6999 edges drawn from the
// LCG seeded 3650 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing
// across cases. First a chain of 999
// edges (i, i + 1) of weight 10, which
// alone would cost 9990. Then 6000
// random edges spanning forward: u
// uniform in 0..949, span uniform in
// 1..50, v = u + span. Half point
// forward, u -> v with weight
// max(1, 10 * span - draw % 30); half
// point backward, v -> u with weight
// max(1, 5 * span - draw % 15), so the
// cheap way along them is the reversal
// u -> v at twice the weight. Either
// way a random edge undercuts the chain
// over its span by a little, never by
// enough to settle the destination
// early: labels sweep essentially the
// whole graph, forward traversals and
// reversals competing for every label,
// and answers land near 5900.
// Generation is inside the timed
// region for every implementation.
// The sink folds every answer as
// check = (check * 131 + ans + 2) %
// 1000000007 and prints "120 cases:
// checksum N".

use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn min_cost(n: i64, edges: &[[i64; 3]]) -> i64 {
    if n < 1 {
        return -1;
    }
    if n == 1 {
        return 0;
    }
    let mut adj: Vec<Vec<(i64, i64)>> =
        vec![Vec::new(); n as usize];
    for e in edges {
        adj[e[0] as usize].push((e[1], e[2]));
        adj[e[1] as usize].push((e[0], 2 * e[2]));
    }
    let mut dist: Vec<i64> =
        vec![4000000000; n as usize];
    dist[0] = 0;
    let mut queue: BinaryHeap<Reverse<(i64, i64)>> =
        BinaryHeap::new();
    queue.push(Reverse((0, 0)));
    while let Some(Reverse((d, u))) = queue.pop() {
        if d != dist[u as usize] {
            continue;
        }
        if u == n - 1 {
            return d;
        }
        for &(v, w) in &adj[u as usize] {
            if d + w < dist[v as usize] {
                dist[v as usize] = d + w;
                queue.push(Reverse((d + w, v)));
            }
        }
    }
    -1
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let n: i64 = 1000;
    let mut state: i64 = 3650;
    let mut check: i64 = 0;
    for _case in 0..120 {
        let mut edges: Vec<[i64; 3]> = Vec::new();
        for i in 0..999i64 {
            edges.push([i, i + 1, 10]);
        }
        for _e in 0..6000 {
            let u = next_random(&mut state) % 950;
            let span =
                1 + next_random(&mut state) % 50;
            let v = u + span;
            let kind = next_random(&mut state) % 2;
            let jit = next_random(&mut state);
            if kind == 0 {
                let raw = 10 * span - jit % 30;
                let w = if raw < 1 { 1 } else { raw };
                edges.push([u, v, w]);
            } else {
                let raw = 5 * span - jit % 15;
                let w = if raw < 1 { 1 } else { raw };
                edges.push([v, u, w]);
            }
        }
        let ans = min_cost(n, &edges);
        check = (check * 131 + ans + 2) % 1000000007;
    }
    println!("120 cases: checksum {}", check);
}
