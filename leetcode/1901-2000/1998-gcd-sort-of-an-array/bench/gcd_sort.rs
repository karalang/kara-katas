// LeetCode #1998: GCD Sort of an Array -- bench, the ★ arm in Rust

fn find(parent: &mut [i64], x: i64) -> i64 {
    let mut x = x;
    while parent[x as usize] != x {
        parent[x as usize] = parent[parent[x as usize] as usize];
        x = parent[x as usize];
    }
    x
}

fn gcd_sort(nums: &[i64]) -> bool {
    let most = *nums.iter().max().unwrap();
    let mut smallest: Vec<i64> = (0..most + 1).collect();
    let mut p = 2;
    while p * p <= most {
        if smallest[p as usize] == p {
            let mut m = p * p;
            while m <= most {
                if smallest[m as usize] == m {
                    smallest[m as usize] = p;
                }
                m += p;
            }
        }
        p += 1;
    }
    let mut parent: Vec<i64> = (0..most + 1).collect();
    for &v in nums {
        let mut x = v;
        while x > 1 {
            let q = smallest[x as usize];
            let (a, b) = (find(&mut parent, v), find(&mut parent, q));
            parent[a as usize] = b;
            while x % q == 0 {
                x /= q;
            }
        }
    }
    let mut sorted = nums.to_vec();
    sorted.sort();
    for i in 0..nums.len() {
        if find(&mut parent, nums[i]) != find(&mut parent, sorted[i]) {
            return false;
        }
    }
    true
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 1998;
    let mut lists: Vec<Vec<i64>> = Vec::new();
    for k in 0..10 {
        let nums: Vec<i64> = (0..30000)
            .map(|_| {
                let v = 2 + next_random(&mut seed) % 99999;
                if k % 2 == 0 { v - v % 2 } else { v }
            })
            .collect();
        lists.push(nums);
    }
    let mut check: i64 = 0;
    for _ in 0..100 {
        check = (check * 3 + if gcd_sort(&lists[(check % 10) as usize]) { 2 } else { 1 }) % 1000000007;
    }
    println!("100 calls: checksum {}", check);
}
