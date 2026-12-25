// Bench for LeetCode #3600: the star
// arm on 80 cases generated in the
// loop. Each case has n = 600 nodes
// and m = 2400 edges drawn from the
// LCG seeded 3600 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing
// across cases. First k is drawn
// uniform in 0..50. Then a chain of
// 599 edges (i, i + 1), each with
// strength 1 + draw % 100000 (so
// 1..32768, the draw range) and must
// with probability 1/8, which keeps
// the graph connected and the must
// edges acyclic. Then 1801 random
// optional edges: u uniform in
// 0..599, v = (u + 1 + draw % 599) %
// 600 so v != u, strength as above.
// Generation is inside the timed
// region for every implementation.
// The sink folds every answer as
// check = (check * 131 + ans + 2) %
// 1000000007 and prints "80 cases:
// checksum N".

fn uf_find(parent: &mut [i64],
        x0: i64) -> i64 {
    let mut x = x0;
    while parent[x as usize] != x {
        parent[x as usize] =
            parent[parent[x as usize] as usize];
        x = parent[x as usize];
    }
    x
}

fn uf_union(parent: &mut [i64],
        a: i64, b: i64) -> bool {
    let ra = uf_find(parent, a);
    let rb = uf_find(parent, b);
    if ra == rb {
        return false;
    }
    parent[ra as usize] = rb;
    true
}

fn star_feasible(n: i64,
        edges: &[[i64; 4]],
        k: i64, lim: i64) -> bool {
    let mut parent: Vec<i64> =
        (0..n).collect();
    let mut unions: i64 = 0;
    for e in edges {
        if e[3] == 1 {
            if e[2] < lim {
                return false;
            }
            if !uf_union(&mut parent, e[0], e[1]) {
                return false;
            }
            unions += 1;
        }
    }
    for e in edges {
        if e[3] != 1 && e[2] >= lim {
            if uf_union(&mut parent, e[0], e[1]) {
                unions += 1;
            }
        }
    }
    let mut used: i64 = 0;
    for e in edges {
        if e[3] != 1 && e[2] < lim
                && 2 * e[2] >= lim {
            if uf_union(&mut parent, e[0], e[1]) {
                unions += 1;
                used += 1;
                if used > k {
                    return false;
                }
            }
        }
    }
    unions == n - 1
}

fn max_stability(n: i64,
        edges: &[[i64; 4]], k: i64) -> i64 {
    if n < 2 || k < 0 || edges.is_empty() {
        return -1;
    }
    let mut has_must = false;
    let mut min_must: i64 = 0;
    let mut max_opt: i64 = 0;
    for e in edges {
        if e[3] == 1 {
            if !has_must || e[2] < min_must {
                min_must = e[2];
            }
            has_must = true;
        } else if e[2] > max_opt {
            max_opt = e[2];
        }
    }
    let mut hi = if has_must { min_must }
        else { 2 * max_opt };
    let mut lo: i64 = 1;
    let mut ans: i64 = -1;
    while lo <= hi {
        let mid = lo + (hi - lo) / 2;
        if star_feasible(n, edges, k, mid) {
            ans = mid;
            lo = mid + 1;
        } else {
            hi = mid - 1;
        }
    }
    ans
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let n: i64 = 600;
    let mut state: i64 = 3600;
    let mut check: i64 = 0;
    for _case in 0..80 {
        let k = next_random(&mut state) % 51;
        let mut edges: Vec<[i64; 4]> =
            Vec::new();
        for i in 0..599i64 {
            let s = 1
                + next_random(&mut state)
                    % 100000;
            let must =
                if next_random(&mut state)
                        % 8 == 0
                    { 1 } else { 0 };
            edges.push([i, i + 1, s, must]);
        }
        for _e in 0..1801 {
            let u = next_random(&mut state)
                % 600;
            let v = (u + 1
                + next_random(&mut state)
                    % 599) % 600;
            let s = 1
                + next_random(&mut state)
                    % 100000;
            edges.push([u, v, s, 0]);
        }
        let ans = max_stability(n, &edges, k);
        check = (check * 131 + ans + 2)
            % 1000000007;
    }
    println!("80 cases: checksum {}", check);
}
