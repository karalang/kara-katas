// LeetCode #3565 bench -- Rust: the
// star arm (gated backtracking with
// connectivity and dead-end pruning,
// starts row-major over cells valued
// 0 or 1, directions up, right, down,
// left) on 4000 grids of 4x5
// generated in the loop from the LCG
// (seed 3565): k uniform in 1..4, the
// twenty cells shuffled by Fisher-
// Yates draws and 1..k placed on the
// first k shuffled cells. Generation
// is inside the timed region for
// every implementation. The sink
// folds each result as got = 0 for no
// path, else path length * 1000 +
// first cell id * 40 + last cell id
// (cell id = row * 5 + col), which is
// deterministic because every mirror
// runs the identical search order;
// the checksum folds as check =
// (check * 131 + got % 1000000007 +
// 1) % 1000000007.

const DIRS: [(i64, i64); 4] =
    [(-1, 0), (0, 1), (1, 0), (0, -1)];

fn pruned(m: i64, n: i64, head: i64,
        visited: &[bool], remaining: i64)
        -> bool {
    let mut seen = vec![false; (m * n) as usize];
    let mut stack: Vec<i64> = vec![head];
    seen[head as usize] = true;
    let mut reached: i64 = 0;
    while let Some(u) = stack.pop() {
        let (r, c) = (u / n, u % n);
        for (dr, dc) in DIRS {
            let (x, y) = (r + dr, c + dc);
            if x >= 0 && x < m && y >= 0 && y < n {
                let v = x * n + y;
                if !visited[v as usize]
                        && !seen[v as usize] {
                    seen[v as usize] = true;
                    reached += 1;
                    stack.push(v);
                }
            }
        }
    }
    if reached != remaining {
        return true;
    }
    let mut ends: i64 = 0;
    for u in 0..(m * n) {
        if visited[u as usize] {
            continue;
        }
        let (r, c) = (u / n, u % n);
        let mut degree: i64 = 0;
        let mut sole: i64 = -1;
        for (dr, dc) in DIRS {
            let (x, y) = (r + dr, c + dc);
            if x >= 0 && x < m && y >= 0 && y < n {
                let v = x * n + y;
                if !visited[v as usize] || v == head {
                    degree += 1;
                    sole = v;
                }
            }
        }
        if degree == 0 {
            return true;
        }
        if degree == 1 {
            ends += 1;
            if ends > 1 {
                return true;
            }
            if sole == head && remaining > 1 {
                return true;
            }
        }
    }
    false
}

fn dfs(flat: &[i64], m: i64, n: i64, k: i64,
        u: i64, nxt: i64,
        visited: &mut [bool],
        path: &mut Vec<Vec<i64>>) -> bool {
    visited[u as usize] = true;
    path.push(vec![u / n, u % n]);
    let after = if flat[u as usize] == nxt {
        nxt + 1
    } else {
        nxt
    };
    if path.len() as i64 == m * n {
        if after > k {
            return true;
        }
        path.pop();
        visited[u as usize] = false;
        return false;
    }
    if !pruned(m, n, u, visited,
            m * n - path.len() as i64) {
        let (r, c) = (u / n, u % n);
        for (dr, dc) in DIRS {
            let (x, y) = (r + dr, c + dc);
            if x >= 0 && x < m && y >= 0 && y < n {
                let v = x * n + y;
                if !visited[v as usize]
                        && (flat[v as usize] == 0
                            || flat[v as usize]
                                == after) {
                    if dfs(flat, m, n, k, v, after,
                            visited, path) {
                        return true;
                    }
                }
            }
        }
    }
    path.pop();
    visited[u as usize] = false;
    false
}

fn find_path(grid: &[Vec<i64>], k: i64)
        -> Vec<Vec<i64>> {
    if grid.is_empty() || grid[0].is_empty() {
        return Vec::new();
    }
    let m = grid.len() as i64;
    let n = grid[0].len() as i64;
    let mut flat: Vec<i64> = Vec::new();
    for i in 0..m {
        for j in 0..n {
            flat.push(grid[i as usize][j as usize]);
        }
    }
    let mut visited = vec![false; (m * n) as usize];
    let mut path: Vec<Vec<i64>> = Vec::new();
    for s in 0..(m * n) {
        if flat[s as usize] == 0
                || flat[s as usize] == 1 {
            if dfs(&flat, m, n, k, s, 1,
                    &mut visited, &mut path) {
                return path;
            }
        }
    }
    Vec::new()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3565;
    let mut check: i64 = 0;
    for _case in 0..4000 {
        let k = 1 + next_random(&mut seed) % 4;
        let mut cells: Vec<i64> =
            (0..20).collect();
        let mut i = 19;
        while i > 0 {
            let j = (next_random(&mut seed)
                % (i + 1)) as usize;
            cells.swap(i as usize, j);
            i -= 1;
        }
        let mut grid: Vec<Vec<i64>> =
            vec![vec![0; 5]; 4];
        for v in 1..(k + 1) {
            let cell = cells[(v - 1) as usize];
            grid[(cell / 5) as usize]
                [(cell % 5) as usize] = v;
        }
        let path = find_path(&grid, k);
        let mut got: i64 = 0;
        if !path.is_empty() {
            let first = path[0][0] * 5 + path[0][1];
            let last = path[path.len() - 1][0] * 5
                + path[path.len() - 1][1];
            got = path.len() as i64 * 1000
                + first * 40 + last;
        }
        check = (check * 131
            + got % 1000000007 + 1)
            % 1000000007;
    }
    println!("4000 cases: checksum {}", check);
}
