// Bench for LeetCode #3604: the star
// arm on 120 cases generated in the
// loop. Each case has n = 1000 nodes
// and m = 6999 edges drawn from the
// LCG seeded 3604 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing
// across cases. First a chain of 999
// edges (i, i + 1) with window [4i,
// 4i + 3], which the traveller rides
// arriving at node i at time 4i - 3
// and at the destination at 3993.
// Then 6000 random edges: u uniform in
// 0..999, v = (u + 1 + draw % 999) %
// 1000 so v != u, window start max(0,
// 4v - 10 + draw % 8) and end start +
// draw % 64. Windows open in node
// order, a little before the chain
// reaches their head, so earliest
// arrivals sweep essentially the whole
// graph before the destination settles
// and the random edges compete with
// the chain for every label.
// Generation is inside the timed
// region for every implementation.
// The sink folds every answer as
// check = (check * 131 + ans + 2) %
// 1000000007 and prints "120 cases:
// checksum N".

use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn min_time(n: i64, edges: &[[i64; 4]]) -> i64 {
    if n < 1 {
        return -1;
    }
    if n == 1 {
        return 0;
    }
    let mut adj: Vec<Vec<(i64, i64, i64)>> =
        vec![Vec::new(); n as usize];
    for e in edges {
        adj[e[0] as usize].push((e[1], e[2], e[3]));
    }
    let mut dist: Vec<i64> = vec![4000000000; n as usize];
    dist[0] = 0;
    let mut queue: BinaryHeap<Reverse<(i64, i64)>> =
        BinaryHeap::new();
    queue.push(Reverse((0, 0)));
    while let Some(Reverse((t, u))) = queue.pop() {
        if t != dist[u as usize] {
            continue;
        }
        if u == n - 1 {
            return t;
        }
        for &(v, start, end) in &adj[u as usize] {
            let depart = t.max(start);
            if depart <= end
                    && depart + 1 < dist[v as usize] {
                dist[v as usize] = depart + 1;
                queue.push(Reverse((depart + 1, v)));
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
    let mut state: i64 = 3604;
    let mut check: i64 = 0;
    for _case in 0..120 {
        let mut edges: Vec<[i64; 4]> = Vec::new();
        for i in 0..999i64 {
            edges.push([i, i + 1, 4 * i, 4 * i + 3]);
        }
        for _e in 0..6000 {
            let u = next_random(&mut state) % 1000;
            let v = (u + 1
                + next_random(&mut state) % 999)
                % 1000;
            let raw = 4 * v - 10
                + next_random(&mut state) % 8;
            let start = if raw < 0 { 0 } else { raw };
            let end = start
                + next_random(&mut state) % 64;
            edges.push([u, v, start, end]);
        }
        let ans = min_time(n, &edges);
        check = (check * 131 + ans + 2) % 1000000007;
    }
    println!("120 cases: checksum {}", check);
}
