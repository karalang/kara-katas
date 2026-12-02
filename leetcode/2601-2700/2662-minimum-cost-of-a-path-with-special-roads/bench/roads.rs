// LeetCode #2662: Minimum Cost of a Path With Special Roads -- the ★ arm
// in Rust, benched: Dijkstra over the road ends, the nearest unsettled one
// picked by a scan, the same workload as roads.kara.

fn walk(ax: i64, ay: i64, bx: i64, by: i64) -> i64 {
    (ax - bx).abs() + (ay - by).abs()
}

fn minimum_cost(start: &[i64], target: &[i64], roads: &[Vec<i64>]) -> i64 {
    let k = roads.len();
    let mut dist: Vec<i64> = roads.iter().map(|r| walk(start[0], start[1], r[0], r[1]) + r[4]).collect();
    let mut settled = vec![false; k];
    let mut best = walk(start[0], start[1], target[0], target[1]);
    for _ in 0..k {
        let mut u = usize::MAX;
        for i in 0..k {
            if !settled[i] && (u == usize::MAX || dist[i] < dist[u]) {
                u = i;
            }
        }
        settled[u] = true;
        let (ux, uy) = (roads[u][2], roads[u][3]);
        best = best.min(dist[u] + walk(ux, uy, target[0], target[1]));
        for j in 0..k {
            if !settled[j] {
                let through = dist[u] + walk(ux, uy, roads[j][0], roads[j][1]) + roads[j][4];
                if through < dist[j] {
                    dist[j] = through;
                }
            }
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn between(seed: &mut i64, lo: i64, hi: i64) -> i64 {
    let a = next_random(seed);
    let b = next_random(seed);
    lo + (a * 32768 + b) % (hi - lo + 1)
}

fn draw(seed: &mut i64, span: i64) -> Vec<i64> {
    let x1 = between(seed, 1, span);
    let y1 = between(seed, 1, span);
    let x2 = between(seed, 1, span);
    let y2 = between(seed, 1, span);
    let cost = between(seed, 1, span);
    vec![x1, y1, x2, y2, cost]
}

fn main() {
    let span = 100000i64;
    let k = 1000i64;
    let mut seed = 2662i64;
    let mut roads: Vec<Vec<i64>> = (0..k).map(|_| draw(&mut seed, span)).collect();
    let start = [1i64, 1];
    let target = [span, span];
    let mut check: i64 = 0;
    for pass in 0..100i64 {
        for _ in 0..20 {
            let i = between(&mut seed, 0, k - 1) as usize;
            roads[i] = draw(&mut seed, span);
        }
        let answer = minimum_cost(&start, &target, &roads);
        check = (check * 1009 + answer + pass) % 1000000007;
    }
    println!("100 passes over 1000 roads: checksum {}", check);
}
