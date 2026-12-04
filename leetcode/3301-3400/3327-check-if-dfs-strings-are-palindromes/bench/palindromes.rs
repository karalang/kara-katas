// LeetCode #3327 -- the bench in Rust, the ★ arm: one walk from the root
// writes the post-order string, each node's string the stretch its
// subtree wrote; Manacher's algorithm over the string with `#` between
// letters says whether each stretch is a palindrome. 18 trees of 100000
// nodes.

struct Walk {
    order: Vec<u8>,
    start: Vec<i64>,
    finish: Vec<i64>,
}

fn walk(x: usize, children: &Vec<Vec<usize>>, s: &[u8], w: &mut Walk) {
    w.start[x] = w.order.len() as i64;
    for &y in &children[x] {
        walk(y, children, s, w);
    }
    w.order.push(s[x]);
    w.finish[x] = w.order.len() as i64 - 1;
}

fn find_answer(parent: &[i64], s: &str) -> Vec<bool> {
    let n = parent.len();
    let mut children: Vec<Vec<usize>> = vec![Vec::new(); n];
    for i in 1..n {
        children[parent[i] as usize].push(i);
    }
    let mut w = Walk { order: Vec::new(), start: vec![0; n], finish: vec![0; n] };
    walk(0, &children, s.as_bytes(), &mut w);
    let mut t: Vec<u8> = vec![b'#'];
    for &c in &w.order {
        t.push(c);
        t.push(b'#');
    }
    let m = t.len() as i64;
    let mut radius: Vec<i64> = vec![0; m as usize];
    let mut centre = 0i64;
    let mut right = 0i64;
    for i in 0..m {
        let mut r = if i < right { radius[(2 * centre - i) as usize].min(right - i) } else { 0 };
        while i - r - 1 >= 0 && i + r + 1 < m && t[(i - r - 1) as usize] == t[(i + r + 1) as usize] {
            r += 1;
        }
        radius[i as usize] = r;
        if i + r > right {
            centre = i;
            right = i + r;
        }
    }
    (0..n).map(|x| radius[(w.start[x] + w.finish[x] + 1) as usize] >= w.finish[x] - w.start[x] + 1).collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_letters(seed: &mut i64, n: i64, top: i64) -> String {
    let letters = "abcdefghijklmnopqrstuvwxyz";
    let mut parts: Vec<String> = Vec::new();
    for _ in 0..n {
        let at = (next_random(seed) % top) as usize;
        parts.push(letters[at..at + 1].to_string());
    }
    parts.join("")
}

fn main() {
    // 18 trees of 100000 nodes, the constraints' most, all drawn before
    // any is answered: by turns each node's parent drawn from all the
    // nodes before it, or from the three just before it, so the tree is
    // deep; letters from the first 1 to 3
    let mut seed: i64 = 3327;
    let n: i64 = 100000;
    let mut cases: Vec<(Vec<i64>, String)> = Vec::new();
    for t in 0..18 {
        let parent: Vec<i64> = if t % 2 == 0 {
            (0..n).map(|i| if i == 0 { -1 } else { next_random(&mut seed) % i }).collect()
        } else {
            (0..n).map(|i| if i == 0 { -1 } else { 0.max(i - 1 - next_random(&mut seed) % 3) }).collect()
        };
        let top = 1 + next_random(&mut seed) % 3;
        let s = random_letters(&mut seed, n, top);
        cases.push((parent, s));
    }
    let mut yes: i64 = 0;
    let mut check: i64 = 0;
    for (parent, s) in &cases {
        for a in find_answer(parent, s) {
            let bit = if a { 1 } else { 0 };
            yes += bit;
            check = (check * 3 + bit + 1) % 1000000007;
        }
    }
    println!("{} trees of 100000 nodes: {} palindromes, checksum {}", cases.len(), yes, check);
}
