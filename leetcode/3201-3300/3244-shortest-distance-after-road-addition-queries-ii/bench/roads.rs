// LeetCode #3244 -- no two new roads cross, so a road u -> v whose
// start is still on the shortest route takes every city strictly
// between u and v off it for good, and the distance is the number of
// cities left on it, less one. Each city keeps the next city on the
// route; a road walks that chain from u to v, marking each city it
// passes as gone. Every city goes at most once. O(n + q)

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn shortest_distance_after_queries(n: i64, queries: &[Vec<i64>]) -> Vec<i64> {
    // next[i]: the city after i on the route, or -1 once i is off it
    let mut next: Vec<i64> = (1..=n).collect();
    let mut left = n;
    let mut answer: Vec<i64> = Vec::new();
    for q in queries {
        let (u, v) = (q[0], q[1]);
        if next[u as usize] >= 0 && next[u as usize] < v {
            let mut i = next[u as usize];
            while i < v {
                let after = next[i as usize];
                next[i as usize] = -1;
                left -= 1;
                i = after;
            }
            next[u as usize] = v;
        }
        answer.push(left - 1);
    }
    answer
}

fn split_roads(n: i64, seed: &mut i64) -> Vec<Vec<i64>> {
    // the span 0 .. n - 1 cut at a random city, and each part cut again
    // until it is shorter than 2; each part of length 2 or more is a
    // road on a coin flip, so no two cross; then shuffled
    let mut queries: Vec<Vec<i64>> = Vec::new();
    let mut stack: Vec<(i64, i64)> = vec![(0, n - 1)];
    while let Some((lo, hi)) = stack.pop() {
        if hi - lo >= 2 {
            if next_random(seed) % 2 == 0 {
                queries.push(vec![lo, hi]);
            }
            let mid = lo + 1 + next_random(seed) % (hi - lo - 1);
            stack.push((lo, mid));
            stack.push((mid, hi));
        }
    }
    for i in (1..queries.len()).rev() {
        let j = (next_random(seed) % (i as i64 + 1)) as usize;
        queries.swap(i, j);
    }
    queries
}

fn fold(answer: &[i64]) -> (i64, i64) {
    let mut check = 0;
    for &d in answer {
        check = (check * 31 + d) % 1000000007;
    }
    (answer[answer.len() - 1], check)
}

fn main() {
    // 60 cases of 50000 cities, the roads of a random nested split, all
    // drawn before any is answered
    let mut seed = 3244;
    let cases: Vec<Vec<Vec<i64>>> = (0..60).map(|_| split_roads(50000, &mut seed)).collect();
    let mut total = 0;
    let mut check = 0;
    let mut roads = 0;
    for queries in &cases {
        roads += queries.len();
        let (last, folded) = fold(&shortest_distance_after_queries(50000, queries));
        total += last;
        check = (check * 31 + folded) % 1000000007;
    }
    println!("60 cases of 50000 cities, {} roads: last-distance sum {}, checksum {}", roads, total, check);
}
