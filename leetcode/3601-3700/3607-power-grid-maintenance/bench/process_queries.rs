// Bench for LeetCode #3607: the
// star arm on 3 cases generated in
// the loop. Each case has c =
// 20000 stations, 40000
// connections and 100000 queries
// drawn from the LCG seeded 3607
// -- state = (state * 1103515245
// + 12345) % 2147483648, draw =
// state / 65536 -- continuing
// across cases. Each connection
// is [1 + draw % c, 1 + draw % c]
// and each query is
// [1 + draw % 2, 1 + draw % c],
// so about half the queries take
// a station offline and the rest
// ask. Generation is inside the
// timed region for every
// implementation. The sink folds
// every answer as check =
// (check * 131 + ans + 1) %
// 1000000007, the +1 keeping -1
// nonnegative, and prints
// "3 cases: checksum N".

fn star_find(parent: &mut [i64],
        x0: i64) -> i64 {
    let mut root = x0;
    while parent[root as usize] != root {
        root = parent[root as usize];
    }
    let mut x = x0;
    while parent[x as usize] != root {
        let next = parent[x as usize];
        parent[x as usize] = root;
        x = next;
    }
    root
}

fn process_queries(c: i64,
        connections: &[Vec<i64>],
        queries: &[Vec<i64>]) -> Vec<i64> {
    let n = if c < 0 { 0 } else { c };
    let mut parent: Vec<i64> =
        (0..n + 1).collect();
    let mut size: Vec<i64> =
        vec![1; (n + 1) as usize];
    for e in connections {
        if e.len() < 2 {
            continue;
        }
        let (a, b) = (e[0], e[1]);
        if a < 1 || a > n || b < 1
                || b > n || a == b {
            continue;
        }
        let mut ra = star_find(&mut parent, a);
        let mut rb = star_find(&mut parent, b);
        if ra == rb {
            continue;
        }
        if size[ra as usize]
                < size[rb as usize] {
            std::mem::swap(&mut ra, &mut rb);
        }
        parent[rb as usize] = ra;
        size[ra as usize] += size[rb as usize];
    }
    let mut members: Vec<Vec<i64>> =
        vec![Vec::new(); (n + 1) as usize];
    for x in 1..n + 1 {
        let root = star_find(&mut parent, x);
        members[root as usize].push(x);
    }
    let mut ptr: Vec<i64> =
        vec![0; (n + 1) as usize];
    let mut online: Vec<bool> =
        vec![true; (n + 1) as usize];
    let mut ans: Vec<i64> = Vec::new();
    for q in queries {
        if q.len() < 2 {
            continue;
        }
        let (typ, x) = (q[0], q[1]);
        if x < 1 || x > n {
            if typ == 1 {
                ans.push(-1);
            }
            continue;
        }
        if typ == 2 {
            online[x as usize] = false;
        } else if typ == 1 {
            if online[x as usize] {
                ans.push(x);
            } else {
                let root =
                    star_find(&mut parent, x);
                let row = &members[root as usize];
                while ptr[root as usize]
                        < row.len() as i64
                        && !online[row[ptr[root
                            as usize] as usize]
                            as usize] {
                    ptr[root as usize] += 1;
                }
                if ptr[root as usize]
                        < row.len() as i64 {
                    ans.push(row[ptr[root
                        as usize] as usize]);
                } else {
                    ans.push(-1);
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
    let c: i64 = 20000;
    let mut state: i64 = 3607;
    let mut check: i64 = 0;
    for _case in 0..3 {
        let mut connections: Vec<Vec<i64>> =
            Vec::new();
        for _i in 0..40000 {
            connections.push(vec![
                1 + next_random(&mut state) % c,
                1 + next_random(&mut state)
                    % c]);
        }
        let mut queries: Vec<Vec<i64>> =
            Vec::new();
        for _i in 0..100000 {
            queries.push(vec![
                1 + next_random(&mut state) % 2,
                1 + next_random(&mut state)
                    % c]);
        }
        let ans = process_queries(c,
            &connections, &queries);
        for a in ans {
            check = (check * 131 + a + 1)
                % 1000000007;
        }
    }
    println!("3 cases: checksum {}", check);
}
