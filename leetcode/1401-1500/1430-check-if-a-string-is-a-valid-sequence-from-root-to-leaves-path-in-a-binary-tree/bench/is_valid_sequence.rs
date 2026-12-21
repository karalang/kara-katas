// LeetCode #1430 bench -- Rust: the star arm (DFS stack) on 50 rounds
// of a 100000-node heap tree with 0/1 values against a fixed 17-long
// sequence, LCG-drawn.

fn is_valid_sequence(val: &[i32], left: &[i64], right: &[i64], arr: &[i32]) -> bool {
    if val.is_empty() || arr.is_empty() {
        return false;
    }
    let mut stack: Vec<(i64, i64)> = vec![(0, 0)];
    while let Some((node, index)) = stack.pop() {
        if val[node as usize] != arr[index as usize] {
            continue;
        }
        let is_leaf = left[node as usize] == -1 && right[node as usize] == -1;
        if is_leaf {
            if index == arr.len() as i64 - 1 {
                return true;
            }
            continue;
        }
        if index == arr.len() as i64 - 1 {
            continue;
        }
        if left[node as usize] != -1 {
            stack.push((left[node as usize], index + 1));
        }
        if right[node as usize] != -1 {
            stack.push((right[node as usize], index + 1));
        }
    }
    false
}

fn main() {
    let mut seed: i64 = 1430;
    let mut arr = Vec::with_capacity(17);
    for _ in 0..17 {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        arr.push(((seed / 65536) % 2) as i32);
    }
    let n: i64 = 100000;
    let left: Vec<i64> = (0..n).map(|i| if 2 * i + 1 < n { 2 * i + 1 } else { -1 }).collect();
    let right: Vec<i64> = (0..n).map(|i| if 2 * i + 2 < n { 2 * i + 2 } else { -1 }).collect();
    let mut check: i64 = 0;
    for _ in 0..50 {
        let mut val = Vec::with_capacity(n as usize);
        for _ in 0..n {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            val.push(((seed / 65536) % 2) as i32);
        }
        let got = is_valid_sequence(&val, &left, &right, &arr);
        check = (check * 131 + if got { 1 } else { 0 }) % 1000000007;
    }
    println!("50 rounds of 100000 nodes: checksum {}", check);
}
