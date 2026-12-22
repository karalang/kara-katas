// LeetCode #1490 bench -- Rust: the star arm (recursive struct
// Node, recursive deep clone, level-order serialize) on 20 rounds
// of a 100000-node arity-3 heap-shaped tree, values from the LCG.

#[derive(Clone)]
struct Node {
    val: i64,
    children: Vec<Node>,
}

fn build_node(i: usize, val: &[i64]) -> Node {
    let mut kids = Vec::new();
    for k in 1..4 {
        if 3 * i + k < val.len() {
            kids.push(build_node(3 * i + k, val));
        }
    }
    Node { val: val[i], children: kids }
}

fn clone_node(node: &Node) -> Node {
    Node {
        val: node.val,
        children: node.children.iter().map(clone_node).collect(),
    }
}

fn serialize_node(root: &Node) -> Vec<i64> {
    let mut out = vec![root.val, -1];
    let mut level: Vec<&Node> = vec![root];
    while !level.is_empty() {
        let mut next: Vec<&Node> = Vec::new();
        for node in level {
            for c in &node.children {
                out.push(c.val);
                next.push(c);
            }
            out.push(-1);
        }
        level = next;
    }
    while out.last() == Some(&-1) {
        out.pop();
    }
    out
}

fn main() {
    let mut seed: i64 = 1490;
    let mut check: i64 = 0;
    for _ in 0..20 {
        let mut val = Vec::with_capacity(100000);
        for _ in 0..100000 {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            val.push((seed / 65536) % 1000);
        }
        let tokens = serialize_node(&clone_node(&build_node(0, &val)));
        check = (check * 131 + tokens.len() as i64 + 2) % 1000000007;
        for x in tokens {
            check = (check * 131 + x + 2) % 1000000007;
        }
    }
    println!("20 rounds of 100000 nodes: checksum {}", check);
}
