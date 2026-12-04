// LeetCode #3331 -- the bench in Rust, the ★ arm: one walk keeps, for each
// letter, the stack of ancestors that carry it, and a node's new parent
// is the top of its letter's stack, or its old parent; a second walk over
// the new tree adds up the sizes. 22 trees of 100000 nodes.

struct Change {
    stacks: Vec<Vec<i64>>,
    new_parent: Vec<i64>,
}

fn reparent(x: usize, children: &Vec<Vec<usize>>, letters: &[u8], parent: &[i64], c: &mut Change) {
    let letter = (letters[x] - b'a') as usize;
    if x > 0 {
        let stack = &c.stacks[letter];
        c.new_parent[x] = if stack.is_empty() { parent[x] } else { stack[stack.len() - 1] };
    }
    c.stacks[letter].push(x as i64);
    for &y in &children[x] {
        reparent(y, children, letters, parent, c);
    }
    c.stacks[letter].pop();
}

fn size_of(x: usize, children: &Vec<Vec<usize>>, sizes: &mut Vec<i64>) -> i64 {
    let mut total = 1;
    for &y in &children[x] {
        total += size_of(y, children, sizes);
    }
    sizes[x] = total;
    total
}

fn find_subtree_sizes(parent: &[i64], s: &str) -> Vec<i64> {
    let n = parent.len();
    let mut children: Vec<Vec<usize>> = vec![Vec::new(); n];
    for i in 1..n {
        children[parent[i] as usize].push(i);
    }
    let mut c = Change { stacks: vec![Vec::new(); 26], new_parent: vec![-1; n] };
    reparent(0, &children, s.as_bytes(), parent, &mut c);
    let mut changed: Vec<Vec<usize>> = vec![Vec::new(); n];
    for i in 1..n {
        changed[c.new_parent[i] as usize].push(i);
    }
    let mut sizes: Vec<i64> = vec![0; n];
    size_of(0, &changed, &mut sizes);
    sizes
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
    // 22 trees of 100000 nodes, the constraints' most, all drawn before
    // any is answered: by turns each node's parent drawn from all the
    // nodes before it, or from the three just before it, so the tree is
    // deep; letters from the first 1 to 26
    let mut seed: i64 = 3331;
    let n: i64 = 100000;
    let mut cases: Vec<(Vec<i64>, String)> = Vec::new();
    for t in 0..22 {
        let parent: Vec<i64> = if t % 2 == 0 {
            (0..n).map(|i| if i == 0 { -1 } else { next_random(&mut seed) % i }).collect()
        } else {
            (0..n).map(|i| if i == 0 { -1 } else { 0.max(i - 1 - next_random(&mut seed) % 3) }).collect()
        };
        let top = 1 + next_random(&mut seed) % 26;
        let s = random_letters(&mut seed, n, top);
        cases.push((parent, s));
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for (parent, s) in &cases {
        for z in find_subtree_sizes(parent, s) {
            total += z;
            check = (check * 31 + z) % 1000000007;
        }
    }
    println!("{} trees of 100000 nodes: sum {}, checksum {}", cases.len(), total, check);
}
