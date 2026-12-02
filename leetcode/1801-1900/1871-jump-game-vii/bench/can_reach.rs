// LeetCode #1871: Jump Game VII -- the bench in Rust: the same ★ algorithm
// and workload as can_reach.kara.

fn can_reach(s: &str, min_jump: usize, max_jump: usize) -> bool {
    let c = s.as_bytes();
    let n = c.len();
    let mut reach = vec![false; n];
    reach[0] = true;
    let mut open = 0;
    for i in 1..n {
        if i >= min_jump && reach[i - min_jump] {
            open += 1;
        }
        if i > max_jump && reach[i - max_jump - 1] {
            open -= 1;
        }
        reach[i] = open > 0 && c[i] == b'0';
    }
    reach[n - 1]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1871;
    let mut strings: Vec<String> = Vec::new();
    for _ in 0..200 {
        let lean = 5 + next_random(&mut seed) % 5;
        let mut s = String::from("0");
        for _ in 1..10000 {
            s.push(if next_random(&mut seed) % 10 < lean { '0' } else { '1' });
        }
        strings.push(s);
    }
    let mut check: i64 = 0;
    for call in 0..10000i64 {
        let r = check * 7 + call;
        let min_jump = 1 + r % 5;
        let max_jump = min_jump + r / 5 % 10;
        let yes = can_reach(&strings[(r % 200) as usize], min_jump as usize, max_jump as usize);
        check = (check * 31 + if yes { 2 } else { 1 }) % 1000000007;
    }
    println!("10000 calls: checksum {check}");
}
