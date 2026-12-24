// LeetCode #2534 bench -- Rust: the star arm (event-driven
// two-queue simulation, head-index queues, idle jump) on 50
// random cases from the LCG: 1..32768 persons each, arrivals
// advancing one second about every fourth person so queues
// build up and both preferences run in long stretches,
// state a coin flip from the same draw.

fn time_taken(arrival: &[i64], state: &[i64]) -> Vec<i64> {
    let n = arrival.len();
    let mut ans: Vec<i64> = vec![0; n];
    let mut enter: Vec<i64> = Vec::new();
    let mut exit: Vec<i64> = Vec::new();
    let mut enter_head = 0usize;
    let mut exit_head = 0usize;
    let mut i = 0usize;
    let mut t: i64 = 0;
    let mut pref: i64 = 1;
    while i < n || enter_head < enter.len() || exit_head < exit.len() {
        if enter_head >= enter.len() && exit_head >= exit.len()
            && i < n && arrival[i] > t
        {
            t = arrival[i];
            pref = 1;
        }
        while i < n && arrival[i] <= t {
            if state[i] == 0 {
                enter.push(i as i64);
            } else {
                exit.push(i as i64);
            }
            i += 1;
        }
        let choose_enter = enter_head < enter.len()
            && (pref == 0 || exit_head >= exit.len());
        if choose_enter {
            ans[enter[enter_head] as usize] = t;
            enter_head += 1;
            pref = 0;
        } else {
            ans[exit[exit_head] as usize] = t;
            exit_head += 1;
            pref = 1;
        }
        t += 1;
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2534;
    let mut check: i64 = 0;
    for _ in 0..50 {
        let n = 1 + next_random(&mut seed) % 32768;
        let mut arrival: Vec<i64> = Vec::new();
        let mut state: Vec<i64> = Vec::new();
        let mut t: i64 = 0;
        for i in 0..n {
            let r = next_random(&mut seed);
            if i > 0 && (r / 2) % 4 == 0 {
                t += 1;
            }
            arrival.push(t);
            state.push(r % 2);
        }
        let ans = time_taken(&arrival, &state);
        for v in ans.iter() {
            check = (check * 131 + v) % 1000000007;
        }
    }
    println!("50 random cases: checksum {}", check);
}
