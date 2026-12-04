// LeetCode #1882: Process Tasks Using Servers -- the bench in Rust: the same
// ★ algorithm and workload as assign_tasks.kara.
use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn assign_tasks(servers: &[i64], tasks: &[i64]) -> Vec<i64> {
    let mut free: BinaryHeap<Reverse<(i64, i64)>> = BinaryHeap::new();
    for (i, &w) in servers.iter().enumerate() {
        free.push(Reverse((w, i as i64)));
    }
    let mut busy: BinaryHeap<Reverse<(i64, i64, i64)>> = BinaryHeap::new();
    let mut ans: Vec<i64> = Vec::new();
    for (j, &t) in tasks.iter().enumerate() {
        let j = j as i64;
        while let Some(&Reverse((at, _, _))) = busy.peek() {
            if at > j {
                break;
            }
            let Reverse((_, w, i)) = busy.pop().unwrap();
            free.push(Reverse((w, i)));
        }
        if let Some(Reverse((w, i))) = free.pop() {
            busy.push(Reverse((j + t, w, i)));
            ans.push(i);
        } else {
            let Reverse((at, w, i)) = busy.pop().unwrap();
            busy.push(Reverse((at + t, w, i)));
            ans.push(i);
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1882;
    let mut cases: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..50 {
        let servers: Vec<i64> = (0..1000).map(|_| 1 + next_random(&mut seed) % 100000).collect();
        let tasks: Vec<i64> = (0..10000).map(|_| 1 + next_random(&mut seed) % 2000).collect();
        cases.push((servers, tasks));
    }
    let mut check: i64 = 0;
    for call in 0..1000i64 {
        let (servers, tasks) = &cases[((check * 7 + call) % 50) as usize];
        let ans = assign_tasks(servers, tasks);
        for &i in ans.iter() {
            check = (check * 31 + i) % 1000000007;
        }
    }
    println!("1000 calls: checksum {check}");
}
