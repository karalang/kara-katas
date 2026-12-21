
fn solve(left: &[i32], right: &[i32], cleft: &[i32], cright: &[i32], croot: i64, target: i64) -> i64 {
    let mut stack = vec![(0i64, croot)];
    while let Some((node, clone)) = stack.pop() {
        if node == target { return clone; }
        if left[node as usize] >= 0 { stack.push((left[node as usize] as i64, cleft[clone as usize] as i64)); }
        if right[node as usize] >= 0 { stack.push((right[node as usize] as i64, cright[clone as usize] as i64)); }
    }
    -1
}

fn drawn(seed: &mut i64, n: i64) -> (Vec<i32>, Vec<i32>, Vec<i32>, Vec<i32>, i64) {
    let (mut left, mut right) = (vec![-1i32; n as usize], vec![-1i32; n as usize]);
    for i in 1..n {
        let parent = ((i - 1) / 2) as usize;
        if i % 2 == 1 { left[parent] = i as i32; } else { right[parent] = i as i32; }
    }
    let mut perm: Vec<i64> = (0..n).collect();
    let mut i = n - 1;
    while i > 0 {
        *seed = (*seed * 1103515245 + 12345) % 2147483648;
        let j = ((*seed / 65536) % (i + 1)) as usize;
        perm.swap(i as usize, j);
        i -= 1;
    }
    let (mut cleft, mut cright) = (vec![-1i32; n as usize], vec![-1i32; n as usize]);
    for node in 0..n as usize {
        if left[node] >= 0 { cleft[perm[node] as usize] = perm[left[node] as usize] as i32; }
        if right[node] >= 0 { cright[perm[node] as usize] = perm[right[node] as usize] as i32; }
    }
    (left, right, cleft, cright, perm[0])
}
fn main() {
    let mut seed: i64 = 1398;
    let mut check: i64 = 0;
    for _ in 0..200 {
        let (left, right, cleft, cright, croot) = drawn(&mut seed, 100000);
        check = (check * 131 + solve(&left, &right, &cleft, &cright, croot, 99999)) % 1000000007;
    }
    println!("1398 bench checksum {}", check);
}
