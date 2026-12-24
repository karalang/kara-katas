// LeetCode #3526 bench -- Rust: the
// star arm (implicit treap with lazy
// reversal) on 10 cases of n = 20000
// elements and q = 20000 queries from
// the LCG (seed 3526). Values are
// (r * 32749) % 1000000000; each query
// draws type, two positions and a
// value. Generation is inside the
// timed region. The checksum folds in
// each recorded answer.

struct Node {
    val: i64,
    prio: i64,
    sz: i64,
    xorsum: i64,
    rev: bool,
    left: Option<Box<Node>>,
    right: Option<Box<Node>>,
}

fn get_sz(t: &Option<Box<Node>>) -> i64 {
    match t {
        Some(n) => n.sz,
        None => 0,
    }
}

fn get_xor(t: &Option<Box<Node>>) -> i64 {
    match t {
        Some(n) => n.xorsum,
        None => 0,
    }
}

fn upd(t: &mut Node) {
    t.sz = 1 + get_sz(&t.left) + get_sz(&t.right);
    t.xorsum =
        get_xor(&t.left) ^ t.val ^ get_xor(&t.right);
}

fn push(t: &mut Node) {
    if t.rev {
        std::mem::swap(&mut t.left, &mut t.right);
        if let Some(c) = &mut t.left {
            c.rev = !c.rev;
        }
        if let Some(c) = &mut t.right {
            c.rev = !c.rev;
        }
        t.rev = false;
    }
}

// Cut after the first k elements.
fn split(
    t: Option<Box<Node>>,
    k: i64,
) -> (Option<Box<Node>>, Option<Box<Node>>) {
    match t {
        None => (None, None),
        Some(mut n) => {
            push(&mut n);
            if get_sz(&n.left) >= k {
                let (l, r) = split(n.left.take(), k);
                n.left = r;
                upd(&mut n);
                (l, Some(n))
            } else {
                let left_sz = get_sz(&n.left);
                let (l, r) =
                    split(n.right.take(), k - left_sz - 1);
                n.right = l;
                upd(&mut n);
                (Some(n), r)
            }
        }
    }
}

fn merge(
    a: Option<Box<Node>>,
    b: Option<Box<Node>>,
) -> Option<Box<Node>> {
    match a {
        None => b,
        Some(mut x) => match b {
            None => Some(x),
            Some(mut y) => {
                if x.prio < y.prio {
                    push(&mut x);
                    x.right = merge(x.right.take(), Some(y));
                    upd(&mut x);
                    Some(x)
                } else {
                    push(&mut y);
                    y.left = merge(Some(x), y.left.take());
                    upd(&mut y);
                    Some(y)
                }
            }
        },
    }
}

fn get_results(nums: &[i64], queries: &[Vec<i64>]) -> Vec<i64> {
    let mut root: Option<Box<Node>> = None;
    for (i, &val) in nums.iter().enumerate() {
        root = merge(
            root,
            Some(Box::new(Node {
                val,
                prio: ((i as i64 + 1) * 2654435761)
                    % 2147483647,
                sz: 1,
                xorsum: val,
                rev: false,
                left: None,
                right: None,
            })),
        );
    }
    let mut ans: Vec<i64> = Vec::new();
    for q in queries {
        if q[0] == 1 {
            let (a, bc) = split(root, q[1]);
            let (b, c) = split(bc, 1);
            let mut b = b;
            if let Some(n) = &mut b {
                n.val = q[2];
                upd(n);
            }
            root = merge(a, merge(b, c));
        } else if q[0] == 2 {
            let (a, bc) = split(root, q[1]);
            let (b, c) = split(bc, q[2] - q[1] + 1);
            ans.push(get_xor(&b));
            root = merge(a, merge(b, c));
        } else {
            let (a, bc) = split(root, q[1]);
            let (b, c) = split(bc, q[2] - q[1] + 1);
            let mut b = b;
            if let Some(n) = &mut b {
                n.rev = !n.rev;
            }
            root = merge(a, merge(b, c));
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3526;
    let mut check: i64 = 0;
    for _case in 0..10 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..20000 {
            nums.push(
                (next_random(&mut seed) * 32749)
                    % 1000000000,
            );
        }
        let mut queries: Vec<Vec<i64>> = Vec::new();
        for _i in 0..20000 {
            let t = 1 + next_random(&mut seed) % 3;
            let x = next_random(&mut seed);
            let y = next_random(&mut seed);
            let v = next_random(&mut seed);
            if t == 1 {
                queries.push(vec![
                    1,
                    x % 20000,
                    (v * 32749) % 1000000000,
                ]);
            } else {
                let mut lo = x % 20000;
                let mut hi = y % 20000;
                if lo > hi {
                    std::mem::swap(&mut lo, &mut hi);
                }
                queries.push(vec![t, lo, hi]);
            }
        }
        let ans = get_results(&nums, &queries);
        for x in ans {
            check = (check * 131 + x) % 1000000007;
        }
    }
    println!("10 cases: checksum {}", check);
}
