// LeetCode #3437 bench -- Rust: the star arm
// (backtracking over the parity class each position
// requires) on 300 queries from the LCG, n in 8..10.
// The checksum folds in the permutation count and
// every entry of every permutation. Generation is
// inside the timed region.

fn dfs(n: i64, used: i64, path: &mut Vec<i64>, results: &mut Vec<Vec<i64>>) {
    if path.len() as i64 == n {
        results.push(path.clone());
        return;
    }
    let need = if path.is_empty() {
        2
    } else {
        1 - path[path.len() - 1] % 2
    };
    for v in 1..n + 1 {
        if used >> v & 1 == 1 {
            continue;
        }
        if need != 2 && v % 2 != need {
            continue;
        }
        path.push(v);
        dfs(n, used | (1 << v), path, results);
        path.pop();
    }
}

fn permute(n: i64) -> Vec<Vec<i64>> {
    let mut results: Vec<Vec<i64>> = Vec::new();
    let mut path: Vec<i64> = Vec::new();
    dfs(n, 0, &mut path, &mut results);
    results
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3437;
    let mut check: i64 = 0;
    for _q in 0..300 {
        let n = 8 + next_random(&mut seed) % 3;
        let ans = permute(n);
        check = (check * 131 + ans.len() as i64) % 1000000007;
        for v in &ans {
            for &x in v {
                check = (check * 131 + x) % 1000000007;
            }
        }
    }
    println!("300 queries: checksum {}", check);
}
