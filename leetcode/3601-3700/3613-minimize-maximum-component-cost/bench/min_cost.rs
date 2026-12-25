// Bench for LeetCode #3613: the
// star arm on 100 cases
// generated in the loop. Each
// case is a connected graph on n
// = 2000 nodes with m = 6000
// edges drawn from the LCG
// seeded 3613 -- state = (state
// * 1103515245 + 12345) %
// 2147483648, draw = state /
// 65536 -- continuing across
// cases. First k is drawn
// uniform in 1..n. Then a random
// spanning tree: node i (from 1)
// joins a uniform earlier node.
// Then extra edges with uniform
// endpoints (self-loops and
// duplicates allowed; the star
// arm ignores self-loops) until
// there are 6000 edges. Every
// weight is 1 + (draw * 32768 +
// draw) % 1000000, two draws, so
// weights lie in 1..1000000.
// Generation is inside the timed
// region for every
// implementation. The sink folds
// every answer as check = (check
// * 131 + ans + 1) % 1000000007
// and prints "100 cases:
// checksum N".

fn star_find(parent: &mut [i64],
        x0: i64) -> i64 {
    let mut x = x0;
    while parent[x as usize] != x {
        parent[x as usize] =
            parent[parent[x as usize]
                as usize];
        x = parent[x as usize];
    }
    x
}

fn min_cost(n: i64,
        edges: &[Vec<i64>],
        k: i64) -> i64 {
    if n <= 0 || k >= n {
        return 0;
    }
    let target = if k < 1 { 1 } else { k };
    let mut sorted: Vec<Vec<i64>> =
        Vec::new();
    let mut max_w: i64 = 0;
    for e in edges {
        let u = e[0];
        let v = e[1];
        let w = e[2];
        if u >= 0 && u < n && v >= 0
                && v < n && u != v {
            sorted.push(vec![u, v, w]);
            if w > max_w {
                max_w = w;
            }
        }
    }
    sorted.sort_by_key(|e| e[2]);
    let mut parent: Vec<i64> =
        (0..n).collect();
    let mut size: Vec<i64> =
        vec![1; n as usize];
    let mut comps = n;
    let mut ans: i64 = 0;
    for e in &sorted {
        if comps <= target {
            break;
        }
        let ru = star_find(&mut parent, e[0]);
        let rv = star_find(&mut parent, e[1]);
        if ru != rv {
            if size[ru as usize]
                    < size[rv as usize] {
                parent[ru as usize] = rv;
                size[rv as usize] +=
                    size[ru as usize];
            } else {
                parent[rv as usize] = ru;
                size[ru as usize] +=
                    size[rv as usize];
            }
            comps -= 1;
            ans = e[2];
        }
    }
    if comps > target {
        return max_w;
    }
    ans
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn bench_weight(state: &mut i64) -> i64 {
    let hi = next_random(state);
    let lo = next_random(state);
    1 + (hi * 32768 + lo) % 1000000
}

fn main() {
    let n: i64 = 2000;
    let m: usize = 6000;
    let mut state: i64 = 3613;
    let mut check: i64 = 0;
    for _case in 0..100 {
        let k = 1 + next_random(&mut state)
            % n;
        let mut edges: Vec<Vec<i64>> =
            Vec::new();
        for i in 1..n {
            let parent =
                next_random(&mut state) % i;
            let w = bench_weight(&mut state);
            edges.push(vec![i, parent, w]);
        }
        while edges.len() < m {
            let u = next_random(&mut state)
                % n;
            let v = next_random(&mut state)
                % n;
            let w = bench_weight(&mut state);
            edges.push(vec![u, v, w]);
        }
        let ans = min_cost(n, &edges, k);
        check = (check * 131 + ans + 1)
            % 1000000007;
    }
    println!("100 cases: checksum {}", check);
}
