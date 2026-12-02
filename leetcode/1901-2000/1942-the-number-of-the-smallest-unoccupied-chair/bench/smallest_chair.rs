use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn smallest_chair(times: &[[i64; 2]], target_friend: usize) -> i64 {
    let mut order: Vec<usize> = (0..times.len()).collect();
    order.sort_by_key(|&i| times[i][0]);
    let mut free: BinaryHeap<Reverse<i64>> = BinaryHeap::new();
    let mut taken: BinaryHeap<Reverse<(i64, i64)>> = BinaryHeap::new();
    let mut next_chair = 0;
    for &f in &order {
        let arrive = times[f][0];
        while let Some(&Reverse((leave, chair))) = taken.peek() {
            if leave > arrive {
                break;
            }
            free.push(Reverse(chair));
            taken.pop();
        }
        let chair = match free.pop() {
            Some(Reverse(c)) => c,
            None => {
                next_chair += 1;
                next_chair - 1
            }
        };
        if f == target_friend {
            return chair;
        }
        taken.push(Reverse((times[f][1], chair)));
    }
    -1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn two(seed: &mut i64) -> i64 {
    let a = next_random(seed);
    let b = next_random(seed);
    a * 32768 + b
}

fn main() {
    let mut seed: i64 = 1942;
    let mut parties: Vec<Vec<[i64; 2]>> = Vec::new();
    for _ in 0..10 {
        let mut at: Vec<i64> = (1..100001).collect();
        for i in (1..at.len()).rev() {
            let j = (two(&mut seed) % (i as i64 + 1)) as usize;
            at.swap(i, j);
        }
        let mut times = Vec::new();
        for i in 0..10000 {
            let leave = (at[i] + 1 + two(&mut seed) % 20000).min(100000);
            times.push([at[i], leave]);
        }
        parties.push(times);
    }
    let mut check: i64 = 0;
    for _ in 0..300 {
        let chair = smallest_chair(&parties[(check % 10) as usize], (check % 10000) as usize);
        check = (check * 31 + chair + 1) % 1000000007;
    }
    println!("300 calls: checksum {}", check);
}
