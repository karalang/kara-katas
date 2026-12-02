fn can_see_persons_count(heights: &[i64]) -> Vec<i64> {
    let n = heights.len();
    let mut seen = vec![0i64; n];
    let mut stack: Vec<i64> = Vec::new();
    for i in (0..n).rev() {
        while let Some(&top) = stack.last() {
            if top > heights[i] {
                break;
            }
            stack.pop();
            seen[i] += 1;
        }
        if !stack.is_empty() {
            seen[i] += 1;
        }
        stack.push(heights[i]);
    }
    seen
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 1944;
    let mut queues: Vec<Vec<i64>> = Vec::new();
    for _ in 0..10 {
        let mut h: Vec<i64> = (1..100001).collect();
        for i in (1..h.len()).rev() {
            let a = next_random(&mut seed);
            let b = next_random(&mut seed);
            let j = ((a * 32768 + b) % (i as i64 + 1)) as usize;
            h.swap(i, j);
        }
        queues.push(h);
    }
    let mut check: i64 = 0;
    for _ in 0..200 {
        let seen = can_see_persons_count(&queues[(check % 10) as usize]);
        for s in seen {
            check = (check * 31 + s + 1) % 1000000007;
        }
    }
    println!("200 calls: checksum {}", check);
}
