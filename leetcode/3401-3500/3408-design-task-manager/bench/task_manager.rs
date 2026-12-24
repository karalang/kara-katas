// LeetCode #3408 bench -- Rust: the star arm (truth in
// a HashMap, lazy BinaryHeap of (priority, taskId),
// which pops the largest tuple first) on 20 random cases from the LCG: 1..16384 initial
// tasks each (taskIds 0..n-1, users 0..999, priorities
// 0..999999), then n further calls -- edit (3/10) and
// rmv (2/10) naming an initial taskId, which may
// already be gone, add (2/10) of a fresh taskId, and
// exec_top (3/10) -- then a full drain. Every exec_top
// result folds into the checksum by
// (check * 131 + got) % 1000000007. Generation is
// inside the timed region for every implementation.

use std::collections::{BinaryHeap, HashMap};

struct TaskManager {
    info: HashMap<i64, (i64, i64)>,
    heap: BinaryHeap<(i64, i64)>,
}

impl TaskManager {
    fn new(tasks: Vec<(i64, i64, i64)>) -> TaskManager {
        let mut tm = TaskManager {
            info: HashMap::new(),
            heap: BinaryHeap::new(),
        };
        for (user_id, task_id, priority) in tasks {
            tm.add(user_id, task_id, priority);
        }
        tm
    }

    fn add(&mut self, user_id: i64, task_id: i64,
           priority: i64) {
        self.info.insert(task_id, (user_id, priority));
        self.heap.push((priority, task_id));
    }

    fn edit(&mut self, task_id: i64, new_priority: i64) {
        if let Some(&(user_id, _)) = self.info.get(&task_id) {
            self.add(user_id, task_id, new_priority);
        }
    }

    fn rmv(&mut self, task_id: i64) {
        self.info.remove(&task_id);
    }

    fn exec_top(&mut self) -> i64 {
        while let Some((priority, task_id)) = self.heap.pop() {
            if let Some(&(user_id, current)) =
                self.info.get(&task_id)
            {
                if current == priority {
                    self.info.remove(&task_id);
                    return user_id;
                }
            }
        }
        -1
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn fold(check: i64, got: i64) -> i64 {
    (check * 131 + got) % 1000000007
}

fn main() {
    let mut seed: i64 = 3408;
    let mut check: i64 = 0;
    for _ in 0..20 {
        let n = 1 + next_random(&mut seed) % 16384;
        let mut tasks: Vec<(i64, i64, i64)> = Vec::new();
        for task_id in 0..n {
            let user = next_random(&mut seed) % 1000;
            let priority = next_random(&mut seed) % 1000000;
            tasks.push((user, task_id, priority));
        }
        let mut tm = TaskManager::new(tasks);
        let mut added = 0;
        for _ in 0..n {
            let rk = next_random(&mut seed);
            let ra = next_random(&mut seed);
            let rb = next_random(&mut seed);
            if rk % 10 < 3 {
                tm.edit(ra % n, rb % 1000000);
            } else if rk % 10 < 5 {
                tm.rmv(ra % n);
            } else if rk % 10 < 7 {
                tm.add(ra % 1000, n + added, rb % 1000000);
                added += 1;
            } else {
                check = fold(check, tm.exec_top());
            }
        }
        loop {
            let got = tm.exec_top();
            check = fold(check, got);
            if got == -1 {
                break;
            }
        }
    }
    println!("20 random cases: checksum {}", check);
}
