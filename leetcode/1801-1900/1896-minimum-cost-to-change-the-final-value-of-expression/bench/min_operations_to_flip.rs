// LeetCode #1896: Minimum Cost to Change the Final Value of Expression -- the
// bench in Rust: the same ★ algorithm and workload as
// min_operations_to_flip.kara.

fn combine(v1: i64, c1: i64, op: u8, v2: i64, c2: i64) -> (i64, i64) {
    if op == b'&' {
        if v1 == 1 && v2 == 1 {
            (1, c1.min(c2))
        } else if v1 == 0 && v2 == 0 {
            (0, c1.min(c2) + 1)
        } else {
            (0, 1)
        }
    } else if v1 == 0 && v2 == 0 {
        (0, c1.min(c2))
    } else if v1 == 1 && v2 == 1 {
        (1, c1.min(c2) + 1)
    } else {
        (1, 1)
    }
}

fn min_operations_to_flip(expression: &str) -> i64 {
    let mut vals: Vec<i64> = vec![-1];
    let mut costs: Vec<i64> = vec![0];
    let mut ops: Vec<u8> = vec![b' '];
    for b in expression.bytes() {
        let (v, c) = match b {
            b'(' => {
                vals.push(-1);
                costs.push(0);
                ops.push(b' ');
                continue;
            }
            b'&' | b'|' => {
                let top = ops.len() - 1;
                ops[top] = b;
                continue;
            }
            b')' => {
                ops.pop();
                (vals.pop().unwrap(), costs.pop().unwrap())
            }
            _ => (if b == b'1' { 1 } else { 0 }, 1),
        };
        let top = vals.len() - 1;
        if vals[top] < 0 {
            vals[top] = v;
            costs[top] = c;
        } else {
            let (nv, nc) = combine(vals[top], costs[top], ops[top], v, c);
            vals[top] = nv;
            costs[top] = nc;
        }
    }
    costs[0]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1896i64;
    let mut cases: Vec<String> = Vec::new();
    for _ in 0..20 {
        let mut e = String::new();
        let mut depth = 0;
        for i in 0..25000 {
            if next_random(&mut seed) % 3 == 0 {
                e.push('(');
                depth += 1;
            }
            e.push(if next_random(&mut seed) % 2 == 0 { '0' } else { '1' });
            while depth > 0 && next_random(&mut seed) % 3 == 0 {
                e.push(')');
                depth -= 1;
            }
            if i < 24999 {
                e.push(if next_random(&mut seed) % 2 == 0 { '&' } else { '|' });
            }
        }
        for _ in 0..depth {
            e.push(')');
        }
        cases.push(e);
    }
    let mut check: i64 = 0;
    for call in 0..1000i64 {
        let e = &cases[((check * 7 + call) % 20) as usize];
        check = (check * 31 + min_operations_to_flip(e)) % 1000000007;
    }
    println!("1000 calls: checksum {}", check);
}
