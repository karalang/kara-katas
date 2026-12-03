// LeetCode #3243 -- after each new road, a breadth-first search from
// city 0 over the roads so far, every road one unit long, gives the
// distance to city n - 1. O(q (n + q))

use std::collections::HashSet;

fn shortest_distance_after_queries(n: usize, queries: &[[usize; 2]]) -> Vec<i64> {
    let mut roads: Vec<Vec<usize>> = (0..n).map(|i| if i + 1 < n { vec![i + 1] } else { Vec::new() }).collect();
    let mut answer: Vec<i64> = Vec::new();
    for q in queries {
        roads[q[0]].push(q[1]);
        let mut dist = vec![-1i64; n];
        dist[0] = 0;
        let mut queue: Vec<usize> = vec![0];
        let mut head = 0;
        while head < queue.len() {
            let u = queue[head];
            head += 1;
            for i in 0..roads[u].len() {
                let v = roads[u][i];
                if dist[v] < 0 {
                    dist[v] = dist[u] + 1;
                    queue.push(v);
                }
            }
        }
        answer.push(dist[n - 1]);
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_queries(n: i64, count: usize, span: i64, seed: &mut i64) -> Vec<[usize; 2]> {
    // roads u -> v with 2 <= v - u <= span + 1, distinct, up to count
    // of them, fewer when 50 tries a road do not find them
    let mut seen: HashSet<(i64, i64)> = HashSet::new();
    let mut queries: Vec<[usize; 2]> = Vec::new();
    let mut tries = 0;
    while queries.len() < count && tries < 50 * count {
        tries += 1;
        let u = next_random(seed) % (n - 2);
        let v = u + 2 + next_random(seed) % span;
        if v < n && !seen.contains(&(u, v)) {
            seen.insert((u, v));
            queries.push([u as usize, v as usize]);
        }
    }
    queries
}

fn fold(answer: &[i64]) -> (i64, i64) {
    // the last distance, and a checksum of all of them in order
    let mut check = 0i64;
    for &d in answer {
        check = (check * 31 + d) % 1000000007;
    }
    (answer[answer.len() - 1], check)
}

fn main() {
    // 100 cases of 500 cities and 500 roads, the constraints' most, each
    // road of length 2 to 40; all drawn before any is answered
    let mut seed = 3243i64;
    let cases: Vec<Vec<[usize; 2]>> = (0..100).map(|_| random_queries(500, 500, 39, &mut seed)).collect();
    let mut total = 0i64;
    let mut check = 0i64;
    for queries in &cases {
        let (last, folded) = fold(&shortest_distance_after_queries(500, queries));
        total += last;
        check = (check * 31 + folded) % 1000000007;
    }
    println!("100 cases of 500 cities and 500 roads: last-distance sum {}, checksum {}", total, check);
}
