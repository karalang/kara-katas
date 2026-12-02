// Mirror of winner.kara's bench (the ★ arm).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn find_winning_player(skills: &[i64], k: i64) -> i64 {
    let mut front = 0;
    let mut wins = 0;
    for i in 1..skills.len() {
        if skills[i] > skills[front] {
            front = i;
            wins = 1;
        } else {
            wins += 1;
        }
        if wins == k {
            return front as i64;
        }
    }
    front as i64
}

fn main() {
    let mut seed: i64 = 3175;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..20 {
        let mut skills: Vec<i64> = (1..=100000).collect();
        for i in (1..100000usize).rev() {
            let r = next_random(&mut seed) * 32768 + next_random(&mut seed);
            skills.swap(i, (r % (i as i64 + 1)) as usize);
        }
        arrays.push(skills);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for skills in arrays.iter() {
        for p in 0..30 {
            let winner = find_winning_player(skills, 1i64 << p);
            total += winner;
            check = (check * 31 + winner + 1) % 1000000007;
        }
    }
    println!("20 arrays of 100000 skills, 30 values of k: index sum {}, checksum {}", total, check);
}
