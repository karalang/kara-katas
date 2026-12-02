// LeetCode #2672: Number of Adjacent Elements With the Same Color -- the ★
// arm in Rust, benched: a count of equal coloured pairs, each paint taking
// away the place's old pairs and adding its new ones; the same workload as
// adjacent.kara.

fn color_the_array(n: usize, queries: &[(usize, i64)]) -> Vec<i64> {
    let mut colors = vec![0i64; n];
    let mut pairs = 0i64;
    let mut answer = Vec::new();
    for &(i, c) in queries {
        if colors[i] != 0 {
            if i > 0 && colors[i - 1] == colors[i] {
                pairs -= 1;
            }
            if i + 1 < n && colors[i + 1] == colors[i] {
                pairs -= 1;
            }
        }
        colors[i] = c;
        if i > 0 && colors[i - 1] == c {
            pairs += 1;
        }
        if i + 1 < n && colors[i + 1] == c {
            pairs += 1;
        }
        answer.push(pairs);
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn place(seed: &mut i64, n: i64) -> i64 {
    let a = next_random(seed);
    let b = next_random(seed);
    (a * 32768 + b) % n
}

fn main() {
    let n = 200000i64;
    let q = 1000000i64;
    let mut seed = 2672i64;
    let mut queries: Vec<(usize, i64)> = Vec::new();
    for _ in 0..q {
        let i = place(&mut seed, n) as usize;
        let c = next_random(&mut seed) % 4 + 1;
        queries.push((i, c));
    }
    let mut check: i64 = 0;
    for pass in 0..20i64 {
        for _ in 0..1000 {
            let k = place(&mut seed, q) as usize;
            let i = place(&mut seed, n) as usize;
            let c = next_random(&mut seed) % 4 + 1;
            queries[k] = (i, c);
        }
        let answer = color_the_array(n as usize, &queries);
        let total: i64 = answer.iter().sum();
        check = (check * 1009 + total + pass) % 1000000007;
        for j in (0..q as usize).step_by(1000) {
            check = (check * 31 + answer[j]) % 1000000007;
        }
    }
    println!("20 passes over 1000000 queries on 200000 places: checksum {}", check);
}
