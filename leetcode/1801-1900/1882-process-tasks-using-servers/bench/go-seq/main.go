// LeetCode #1882: Process Tasks Using Servers -- the bench in Go: the same
// ★ algorithm and workload as assign_tasks.kara, the two queues
// container/heap over (key, weight, index) triples.
package main

import (
	"container/heap"
	"fmt"
)

type item struct{ at, w, i int64 }

type queue []item

func (q queue) Len() int { return len(q) }
func (q queue) Less(a, b int) bool {
	if q[a].at != q[b].at {
		return q[a].at < q[b].at
	}
	if q[a].w != q[b].w {
		return q[a].w < q[b].w
	}
	return q[a].i < q[b].i
}
func (q queue) Swap(a, b int) { q[a], q[b] = q[b], q[a] }
func (q *queue) Push(x any)   { *q = append(*q, x.(item)) }
func (q *queue) Pop() any {
	old := *q
	x := old[len(old)-1]
	*q = old[:len(old)-1]
	return x
}

var seed int64 = 1882

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

// the free queue keys on (weight, index), kept as (weight, index, 0)
func assignTasks(servers, tasks []int64) []int64 {
	free := &queue{}
	for i, w := range servers {
		heap.Push(free, item{w, int64(i), 0})
	}
	busy := &queue{}
	ans := make([]int64, 0, len(tasks))
	for jj, t := range tasks {
		j := int64(jj)
		for busy.Len() > 0 && (*busy)[0].at <= j {
			b := heap.Pop(busy).(item)
			heap.Push(free, item{b.w, b.i, 0})
		}
		if free.Len() == 0 {
			b := heap.Pop(busy).(item)
			heap.Push(busy, item{b.at + t, b.w, b.i})
			ans = append(ans, b.i)
		} else {
			f := heap.Pop(free).(item)
			heap.Push(busy, item{j + t, f.at, f.w})
			ans = append(ans, f.w)
		}
	}
	return ans
}

func main() {
	servers := make([][]int64, 50)
	tasks := make([][]int64, 50)
	for k := 0; k < 50; k++ {
		servers[k] = make([]int64, 1000)
		for i := range servers[k] {
			servers[k][i] = 1 + nextRandom()%100000
		}
		tasks[k] = make([]int64, 10000)
		for i := range tasks[k] {
			tasks[k][i] = 1 + nextRandom()%2000
		}
	}
	var check int64
	for call := int64(0); call < 1000; call++ {
		k := (check*7 + call) % 50
		for _, i := range assignTasks(servers[k], tasks[k]) {
			check = (check*31 + i) % 1000000007
		}
	}
	fmt.Printf("1000 calls: checksum %d\n", check)
}
