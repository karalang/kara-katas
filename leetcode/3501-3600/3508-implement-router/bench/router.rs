// LeetCode #3508 bench -- Rust: the star arm
// (VecDeque + triple HashSet + per-destination
// timestamp Vec with head index and binary
// search) on one router of limit 10000 driven
// through 1000000 calls generated from the LCG
// (seed 3508), four draws per call: the kind is
// add 6/10, forward 2/10, get_count 2/10; the
// timestamp clock starts at 1 and advances by
// 0..2 on every call, so add timestamps are
// non-decreasing; an add names a source in
// 1..1000 and a destination in 1..64, and a
// get_count names a destination in 1..64 and the
// window ending at the clock, starting 0..4999
// ticks earlier (clamped to 1). Every result
// folds into the checksum by (check * 131 +
// got % 1000000007) % 1000000007, tagged by
// kind: an add folds 11 for true and 10 for
// false; a forward folds 20 when empty,
// otherwise 21 then source, destination and
// timestamp; a get_count folds 30 then the
// count. Generation is inside the timed region
// for every implementation.

use std::collections::{HashMap, HashSet, VecDeque};

struct Router {
    limit: i64,
    queue: VecDeque<(i64, i64, i64)>,
    present: HashSet<(i64, i64, i64)>,
    by_dest: HashMap<i64, (Vec<i64>, usize)>,
}

impl Router {
    fn new(memory_limit: i64) -> Router {
        Router {
            limit: memory_limit,
            queue: VecDeque::with_capacity(
                memory_limit.max(0) as usize),
            present: HashSet::new(),
            by_dest: HashMap::new(),
        }
    }

    fn drop_oldest(&mut self) -> (i64, i64, i64) {
        let packet = self.queue.pop_front().unwrap();
        self.present.remove(&packet);
        let entry = self.by_dest.get_mut(&packet.1).unwrap();
        entry.1 += 1;
        if entry.1 >= 1024 && entry.1 * 2 >= entry.0.len() {
            entry.0.drain(..entry.1);
            entry.1 = 0;
        }
        packet
    }

    fn add_packet(
        &mut self,
        source: i64,
        destination: i64,
        timestamp: i64,
    ) -> bool {
        if self.limit <= 0 {
            return false;
        }
        let packet = (source, destination, timestamp);
        if self.present.contains(&packet) {
            return false;
        }
        if self.queue.len() as i64 >= self.limit {
            self.drop_oldest();
        }
        self.queue.push_back(packet);
        self.present.insert(packet);
        self.by_dest
            .entry(destination)
            .or_insert_with(|| (Vec::new(), 0))
            .0
            .push(timestamp);
        true
    }

    fn forward_packet(&mut self) -> Vec<i64> {
        if self.queue.is_empty() {
            return Vec::new();
        }
        let packet = self.drop_oldest();
        vec![packet.0, packet.1, packet.2]
    }

    fn get_count(
        &self,
        destination: i64,
        start_time: i64,
        end_time: i64,
    ) -> i64 {
        let Some((times, head)) =
            self.by_dest.get(&destination)
        else {
            return 0;
        };
        let lo = times
            .partition_point(|&t| t < start_time)
            .max(*head);
        let hi = times.partition_point(|&t| t <= end_time);
        if hi <= lo {
            0
        } else {
            (hi - lo) as i64
        }
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn fold_check(check: i64, got: i64) -> i64 {
    (check * 131 + got % 1000000007) % 1000000007
}

fn main() {
    let mut seed: i64 = 3508;
    let mut check: i64 = 0;
    let mut clock: i64 = 1;
    let mut router = Router::new(10000);
    for _ in 0..1000000 {
        let rk = next_random(&mut seed);
        let ra = next_random(&mut seed);
        let rb = next_random(&mut seed);
        let rc = next_random(&mut seed);
        clock += rc % 3;
        if rk % 10 < 6 {
            let ok = router.add_packet(
                1 + ra % 1000,
                1 + rb % 64,
                clock,
            );
            check = fold_check(check, if ok { 11 } else { 10 });
        } else if rk % 10 < 8 {
            let p = router.forward_packet();
            if p.is_empty() {
                check = fold_check(check, 20);
            } else {
                check = fold_check(check, 21);
                check = fold_check(check, p[0]);
                check = fold_check(check, p[1]);
                check = fold_check(check, p[2]);
            }
        } else {
            check = fold_check(check, 30);
            check = fold_check(
                check,
                router.get_count(
                    1 + rb % 64,
                    (clock - ra % 5000).max(1),
                    clock,
                ),
            );
        }
    }
    println!("1000000 ops: checksum {}", check);
}
