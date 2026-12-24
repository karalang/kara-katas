// LeetCode #3408 bench -- Go: the star arm (truth in a
// map, lazy container/heap of (priority, taskId)
// entries ordered largest first) on 20 random cases from the LCG: 1..16384 initial
// tasks each (taskIds 0..n-1, users 0..999, priorities
// 0..999999), then n further calls -- edit (3/10) and
// rmv (2/10) naming an initial taskId, which may
// already be gone, add (2/10) of a fresh taskId, and
// exec_top (3/10) -- then a full drain. Every exec_top
// result folds into the checksum by
// (check * 131 + got) % 1000000007. Generation is
// inside the timed region for every implementation.

package main

import (
	"container/heap"
	"fmt"
)

type entry struct {
	priority int64
	taskID   int64
}

type entryHeap []entry

func (h entryHeap) Len() int { return len(h) }
func (h entryHeap) Less(i, j int) bool {
	if h[i].priority != h[j].priority {
		return h[i].priority > h[j].priority
	}
	return h[i].taskID > h[j].taskID
}
func (h entryHeap) Swap(i, j int) { h[i], h[j] = h[j], h[i] }
func (h *entryHeap) Push(x any) {
	*h = append(*h, x.(entry))
}
func (h *entryHeap) Pop() any {
	old := *h
	n := len(old)
	e := old[n-1]
	*h = old[:n-1]
	return e
}

type taskManager struct {
	info map[int64][2]int64
	heap entryHeap
}

func newTaskManager(tasks [][3]int64) *taskManager {
	tm := &taskManager{info: make(map[int64][2]int64)}
	for _, task := range tasks {
		tm.add(task[0], task[1], task[2])
	}
	return tm
}

func (tm *taskManager) add(userID, taskID, priority int64) {
	tm.info[taskID] = [2]int64{userID, priority}
	heap.Push(&tm.heap, entry{priority, taskID})
}

func (tm *taskManager) edit(taskID, newPriority int64) {
	if current, ok := tm.info[taskID]; ok {
		tm.add(current[0], taskID, newPriority)
	}
}

func (tm *taskManager) rmv(taskID int64) {
	delete(tm.info, taskID)
}

func (tm *taskManager) execTop() int64 {
	for tm.heap.Len() > 0 {
		e := heap.Pop(&tm.heap).(entry)
		if current, ok := tm.info[e.taskID]; ok &&
			current[1] == e.priority {
			delete(tm.info, e.taskID)
			return current[0]
		}
	}
	return -1
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func fold(check, got int64) int64 {
	return (check*131 + got) % 1000000007
}

func main() {
	var seed int64 = 3408
	var check int64
	for c := 0; c < 20; c++ {
		n := 1 + nextRandom(&seed)%16384
		tasks := make([][3]int64, 0, n)
		for taskID := int64(0); taskID < n; taskID++ {
			user := nextRandom(&seed) % 1000
			priority := nextRandom(&seed) % 1000000
			tasks = append(tasks,
				[3]int64{user, taskID, priority})
		}
		tm := newTaskManager(tasks)
		var added int64
		for i := int64(0); i < n; i++ {
			rk := nextRandom(&seed)
			ra := nextRandom(&seed)
			rb := nextRandom(&seed)
			switch {
			case rk%10 < 3:
				tm.edit(ra%n, rb%1000000)
			case rk%10 < 5:
				tm.rmv(ra % n)
			case rk%10 < 7:
				tm.add(ra%1000, n+added, rb%1000000)
				added++
			default:
				check = fold(check, tm.execTop())
			}
		}
		for {
			got := tm.execTop()
			check = fold(check, got)
			if got == -1 {
				break
			}
		}
	}
	fmt.Printf("20 random cases: checksum %d\n", check)
}
