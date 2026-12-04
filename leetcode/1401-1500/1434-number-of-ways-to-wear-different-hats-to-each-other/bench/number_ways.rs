fn number_ways(hats: Vec<Vec<i32>>) -> i32 {
    let modulus: i64 = 1000000007;
    let n = hats.len();
    let mut likers: Vec<Vec<usize>> = vec![Vec::new(); 41];
    for (p, liked) in hats.iter().enumerate() {
        for &h in liked.iter() {
            likers[h as usize].push(p);
        }
    }
    let mut ways: Vec<i64> = vec![0; 1 << n];
    ways[0] = 1;
    for h in 1..=40 {
        for mask in (0..1usize << n).rev() {
            if ways[mask] == 0 {
                continue;
            }
            for &p in likers[h].iter() {
                if mask & (1 << p) == 0 {
                    let next = mask | (1 << p);
                    ways[next] = (ways[next] + ways[mask]) % modulus;
                }
            }
        }
    }
    ways[(1 << n) - 1] as i32
}

fn main() {
    let mut seed: i64 = 1434;
    let mut check: i64 = 0;
    for _ in 0..1000 {
        let mut hats: Vec<Vec<i32>> = Vec::new();
        for _ in 0..10 {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            let want = (10 + seed / 65536 % 31) as usize;
            let mut liked: Vec<i32> = Vec::new();
            let mut taken = vec![false; 41];
            while liked.len() < want {
                seed = (seed * 1103515245 + 12345) % 2147483648;
                let h = (1 + seed / 65536 % 40) as usize;
                if !taken[h] {
                    taken[h] = true;
                    liked.push(h as i32);
                }
            }
            hats.push(liked);
        }
        check = (check * 131 + number_ways(hats) as i64) % 1000000007;
    }
    println!("1000 cases of 10 people: checksum {}", check);
}
