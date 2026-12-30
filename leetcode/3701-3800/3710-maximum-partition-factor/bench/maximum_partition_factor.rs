// Bench for LeetCode #3710: the star arm
// on 60 cases of 90 points, coordinates in
// -1000..999 from the LCG seeded 3710,
// continuing across cases; generation is
// inside the timed region. Sink folds each
// answer with (check * 131 + ans) %
// 1000000007.
//

fn dist(points: &Vec<[i64; 2]>, i: usize,
        j: usize) -> i64 {
    (points[i][0] - points[j][0]).abs()
        + (points[i][1] - points[j][1]).abs()
}

fn bipartite(points: &Vec<[i64; 2]>,
        d: i64) -> bool {
    let n = points.len();
    let mut color = vec![-1i64; n];
    for s in 0..n {
        if color[s] >= 0 {
            continue;
        }
        color[s] = 0;
        let mut stack = vec![s];
        while let Some(u) = stack.pop() {
            for v in 0..n {
                if v != u && dist(points, u, v) < d {
                    if color[v] == color[u] {
                        return false;
                    }
                    if color[v] < 0 {
                        color[v] = 1 - color[u];
                        stack.push(v);
                    }
                }
            }
        }
    }
    true
}

fn max_partition_factor(
        points: &Vec<[i64; 2]>) -> i64 {
    if points.len() < 3 {
        return 0;
    }
    let n = points.len();
    let mut distances: Vec<i64> = Vec::new();
    for i in 0..n {
        for j in i + 1..n {
            distances.push(dist(points, i, j));
        }
    }
    distances.sort();
    let mut lo: i64 = 0;
    let mut hi: i64 = distances.len() as i64 - 1;
    let mut best: i64 = 0;
    while lo <= hi {
        let mid = ((lo + hi) / 2) as usize;
        if bipartite(points, distances[mid]) {
            best = distances[mid];
            lo = mid as i64 + 1;
        } else {
            hi = mid as i64 - 1;
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3710;
    let mut check: i64 = 0;
    for _case in 0..60 {
        let mut points: Vec<[i64; 2]> = Vec::new();
        for _t in 0..90 {
            let x = next_random(&mut seed) % 2000
                - 1000;
            let y = next_random(&mut seed) % 2000
                - 1000;
            points.push([x, y]);
        }
        check = (check * 131
            + max_partition_factor(&points))
            % 1000000007;
    }
    println!("60 cases: checksum {}", check);
}
