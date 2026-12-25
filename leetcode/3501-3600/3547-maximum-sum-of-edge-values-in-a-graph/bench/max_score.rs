// LeetCode #3547 bench -- Rust: the star
// arm (closed form: Q - (2n - 1) on a
// path, Q - (2n - 3) on a cycle, with
// Q = 1^2 + ... + n^2) on 200 connected
// graphs generated in the loop from the
// LCG (seed 3547). Each graph has
// n = 10000 nodes in a single path, or
// a single cycle when its kind draw is
// 0 mod 3, with the node order along
// the path or cycle relabelled by a
// Fisher-Yates shuffle driven by the
// same LCG. Generation is inside the
// timed region; the arm itself reads
// only n and the edge count. The
// checksum folds in every answer as
// check = (check * 131 + got + 1) %
// 1000000007.


fn max_score(n: i64,
             edges: &Vec<[i64; 2]>) -> i64 {
    if n <= 1 {
        return 0;
    }
    let q = n * (n + 1) * (2 * n + 1) / 6;
    if edges.len() as i64 == n {
        return q - (2 * n - 3);
    }
    q - (2 * n - 1)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let n: i64 = 10000;
    let mut seed: i64 = 3547;
    let mut check: i64 = 0;
    for _case in 0..200 {
        let kind = next_random(&mut seed) % 3;
        let mut perm: Vec<i64> =
            (0..n).collect();
        let mut i = n - 1;
        while i >= 1 {
            let j = next_random(&mut seed)
                % (i + 1);
            perm.swap(i as usize, j as usize);
            i -= 1;
        }
        let mut edges: Vec<[i64; 2]> =
            Vec::new();
        for k in 0..n - 1 {
            edges.push([perm[k as usize],
                        perm[(k + 1) as usize]]);
        }
        if kind == 0 {
            edges.push([perm[(n - 1) as usize],
                        perm[0]]);
        }
        let got = max_score(n, &edges);
        check = (check * 131 + got + 1)
            % 1000000007;
    }
    println!("200 cases: checksum {}", check);
}
