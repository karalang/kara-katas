// LeetCode #1993: Operations on Tree -- bench, the ★ arm in Rust

struct LockingTree {
    parent: Vec<i64>,
    children: Vec<Vec<usize>>,
    locked: Vec<i64>,
}

impl LockingTree {
    fn new(parent: &[i64]) -> LockingTree {
        let n = parent.len();
        let mut children: Vec<Vec<usize>> = vec![Vec::new(); n];
        for i in 1..n {
            children[parent[i] as usize].push(i);
        }
        LockingTree { parent: parent.to_vec(), children, locked: vec![0; n] }
    }

    fn lock(&mut self, num: usize, user: i64) -> bool {
        if self.locked[num] != 0 {
            return false;
        }
        self.locked[num] = user;
        true
    }

    fn unlock(&mut self, num: usize, user: i64) -> bool {
        if self.locked[num] != user {
            return false;
        }
        self.locked[num] = 0;
        true
    }

    fn upgrade(&mut self, num: usize, user: i64) -> bool {
        if self.locked[num] != 0 {
            return false;
        }
        let mut p = self.parent[num];
        while p != -1 {
            if self.locked[p as usize] != 0 {
                return false;
            }
            p = self.parent[p as usize];
        }
        let mut found = false;
        let mut stack: Vec<usize> = vec![num];
        while let Some(x) = stack.pop() {
            for &c in &self.children[x] {
                if self.locked[c] != 0 {
                    self.locked[c] = 0;
                    found = true;
                }
                stack.push(c);
            }
        }
        if !found {
            return false;
        }
        self.locked[num] = user;
        true
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 1993;
    let mut trees: Vec<Vec<i64>> = Vec::new();
    let mut calls: Vec<Vec<(i64, i64, i64)>> = Vec::new();
    for _ in 0..10 {
        let parent: Vec<i64> = (0..2000i64)
            .map(|i| if i == 0 { -1 } else { i - 1 - next_random(&mut seed) % i.min(3) })
            .collect();
        let ops: Vec<(i64, i64, i64)> = (0..2000)
            .map(|_| {
                let k = next_random(&mut seed) % 5;
                let kind = if k < 2 { 0 } else if k < 3 { 1 } else { 2 };
                let num = next_random(&mut seed) % 2000;
                let user = 1 + next_random(&mut seed) % 10;
                (kind, num, user)
            })
            .collect();
        trees.push(parent);
        calls.push(ops);
    }
    let mut check: i64 = 0;
    for _ in 0..2000 {
        let pick = (check % 10) as usize;
        let mut tree = LockingTree::new(&trees[pick]);
        for &(kind, num, user) in &calls[pick] {
            let ok = match kind {
                0 => tree.lock(num as usize, user),
                1 => tree.unlock(num as usize, user),
                _ => tree.upgrade(num as usize, user),
            };
            check = (check * 31 + if ok { 2 } else { 1 }) % 1000000007;
        }
    }
    println!("2000 runs: checksum {}", check);
}
