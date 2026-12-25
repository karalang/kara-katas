// Bench for LeetCode #3615: the
// star arm on 100 queries, each
// n = 14 with labels over
// {a, b, c, d} and each pair an
// edge with probability 35/100,
// generated in the loop from the
// LCG seeded 3615 -- state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state /
// 65536 -- continuing across
// queries. Labels are drawn
// first (draw % 4), then one
// draw per pair i < j in order
// (edge when draw % 100 < 35).
// Generation is inside the timed
// region for every
// implementation. The sink folds
// every answer as check =
// (check * 131 + ans) %
// 1000000007 and prints
// "100 cases: checksum N".

fn star_push(seen: &mut [bool],
        queue: &mut Vec<(i64, i64, i64)>,
        n: i64, mask: i64, u: i64, v: i64) {
    let x = u.min(v);
    let y = u.max(v);
    let idx = ((mask * n + x) * n + y) as usize;
    if !seen[idx] {
        seen[idx] = true;
        queue.push((mask, x, y));
    }
}

fn max_len(n: i64, edges: &[(i64, i64)],
        label: &[u8]) -> i64 {
    if n < 1 {
        return 0;
    }
    let mut adj: Vec<Vec<i64>> =
        vec![Vec::new(); n as usize];
    for &(u, v) in edges {
        adj[u as usize].push(v);
        adj[v as usize].push(u);
    }
    let total = 1i64 << n;
    let mut seen = vec![false;
        (total * n * n) as usize];
    let mut queue: Vec<(i64, i64, i64)> =
        Vec::new();
    for u in 0..n {
        star_push(&mut seen, &mut queue, n,
            1 << u, u, u);
    }
    for &(u, v) in edges {
        if label[u as usize]
                == label[v as usize] {
            star_push(&mut seen, &mut queue, n,
                (1 << u) | (1 << v), u, v);
        }
    }
    let mut ans: i64 = 1;
    let mut head: usize = 0;
    while head < queue.len() {
        let (mask, u, v) = queue[head];
        head += 1;
        let mut pc: i64 = 0;
        for i in 0..n {
            if mask & (1 << i) != 0 {
                pc += 1;
            }
        }
        if pc > ans {
            ans = pc;
        }
        for ai in 0..adj[u as usize].len() {
            let a = adj[u as usize][ai];
            if mask & (1 << a) == 0 {
                for bi in 0..adj[v as usize].len()
                {
                    let b = adj[v as usize][bi];
                    if b != a
                        && mask & (1 << b) == 0
                        && label[a as usize]
                            == label[b as usize]
                    {
                        star_push(&mut seen,
                            &mut queue, n,
                            mask | (1 << a)
                                | (1 << b),
                            a, b);
                    }
                }
            }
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
    let mut state: i64 = 3615;
    let mut check: i64 = 0;
    for _q in 0..100 {
        let n: i64 = 14;
        let mut label: Vec<u8> = Vec::new();
        for _i in 0..n {
            label.push(b'a'
                + (next_random(&mut state) % 4)
                    as u8);
        }
        let mut edges: Vec<(i64, i64)> =
            Vec::new();
        for i in 0..n {
            for j in i + 1..n {
                if next_random(&mut state) % 100
                        < 35 {
                    edges.push((i, j));
                }
            }
        }
        check = (check * 131
            + max_len(n, &edges, &label))
            % 1000000007;
    }
    println!("100 cases: checksum {}", check);
}
