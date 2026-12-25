// Bench for LeetCode #3608: the
// star arm on 8 cases generated in
// the loop. Each case has n =
// 20000 nodes and m = 30000 edges
// drawn from the LCG seeded 3608
// -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state
// / 65536 -- continuing across
// cases. First k is drawn uniform
// in 1..n. Then each edge draws u
// and v uniform in 0..n-1 and a
// time 1 + (draw * 32768 + draw) %
// 1000000000, two draws, so times
// lie in 1..1000000000.
// Generation is inside the timed
// region for every implementation.
// The sink folds every answer as
// check = (check * 131 + ans) %
// 1000000007 and prints "8 cases:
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

fn min_time(n: i64,
        edges: &[Vec<i64>],
        k: i64) -> i64 {
    if n <= 0 || k <= 1 {
        return 0;
    }
    let target = if k > n { n } else { k };
    let mut sorted: Vec<Vec<i64>> =
        Vec::new();
    for e in edges {
        let u = e[0];
        let v = e[1];
        if u >= 0 && u < n && v >= 0
                && v < n && u != v {
            sorted.push(vec![u, v, e[2]]);
        }
    }
    sorted.sort_by(|a, b| b[2].cmp(&a[2]));
    let mut parent: Vec<i64> =
        (0..n).collect();
    let mut size: Vec<i64> =
        vec![1; n as usize];
    let mut comps = n;
    let mut i: usize = 0;
    while i < sorted.len() {
        let t = sorted[i][2];
        let mut j = i;
        while j < sorted.len()
                && sorted[j][2] == t {
            let ru = star_find(&mut parent,
                sorted[j][0]);
            let rv = star_find(&mut parent,
                sorted[j][1]);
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
            }
            j += 1;
        }
        i = j;
        if comps < target {
            return if t < 0 { 0 } else { t };
        }
    }
    0
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let n: i64 = 20000;
    let m: i64 = 30000;
    let mut state: i64 = 3608;
    let mut check: i64 = 0;
    for _case in 0..8 {
        let k = 1 + next_random(&mut state)
            % n;
        let mut edges: Vec<Vec<i64>> =
            Vec::new();
        for _e in 0..m {
            let u = next_random(&mut state)
                % n;
            let v = next_random(&mut state)
                % n;
            let hi = next_random(&mut state);
            let lo = next_random(&mut state);
            edges.push(vec![u, v,
                1 + (hi * 32768 + lo)
                    % 1000000000]);
        }
        let ans = min_time(n, &edges, k);
        check = (check * 131 + ans)
            % 1000000007;
    }
    println!("8 cases: checksum {}", check);
}
