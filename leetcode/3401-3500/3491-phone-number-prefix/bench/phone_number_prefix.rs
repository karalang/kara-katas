// LeetCode #3491 bench -- Rust: the star arm
// (digit-trie arena, children rows of 10 plus
// terminal flags; insert each number, detecting a
// walk through a terminal node, a duplicate end,
// or an end on a node with children) on 200 cases
// of n = 5000 length-10 digit strings from the LCG
// (seed 3491; equal-length strings can only
// conflict by being equal, so prefix collisions
// are rare and the full trie is built).
// Generation is inside the timed region. The
// checksum folds in each answer as 1 or 0.

fn phone_prefix(numbers: &[String]) -> bool {
    let mut children: Vec<Vec<i64>> = vec![vec![-1; 10]];
    let mut terminal: Vec<bool> = vec![false];
    for s in numbers {
        let mut node = 0usize;
        for c in s.chars() {
            if terminal[node] {
                return false;
            }
            let d = (c as i64 - 48) as usize;
            if children[node][d] == -1 {
                children[node][d] = children.len() as i64;
                children.push(vec![-1; 10]);
                terminal.push(false);
            }
            node = children[node][d] as usize;
        }
        if terminal[node] {
            return false;
        }
        for d in 0..10 {
            if children[node][d] != -1 {
                return false;
            }
        }
        terminal[node] = true;
    }
    true
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3491;
    let mut check: i64 = 0;
    for _case in 0..200 {
        let mut numbers: Vec<String> = Vec::new();
        for _i in 0..5000 {
            let mut s = String::new();
            for _j in 0..10 {
                let d = next_random(&mut seed) % 10;
                s.push((b'0' + d as u8) as char);
            }
            numbers.push(s);
        }
        let bit = if phone_prefix(&numbers) { 1 } else { 0 };
        check = (check * 131 + bit) % 1000000007;
    }
    println!("200 random cases: checksum {}", check);
}
