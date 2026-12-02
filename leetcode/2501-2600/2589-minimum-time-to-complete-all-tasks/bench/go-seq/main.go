// LeetCode #2589: Minimum Time to Complete All Tasks -- the ★ arm in Go,
// benched: the same greedy (sort.Slice by end into a copy) over a bool
// slice of on seconds, and the same workload as tasks.kara.
package main

import (
	"fmt"
	"sort"
)

func findMinimumTime(tasks [][3]int64) int64 {
	order := append([][3]int64(nil), tasks...)
	sort.Slice(order, func(i, j int) bool { return order[i][1] < order[j][1] })
	last := order[len(order)-1][1]
	on := make([]bool, last+1)
	var total int64
	for _, task := range order {
		start, end, need := task[0], task[1], task[2]
		for t := start; t <= end; t++ {
			if on[t] {
				need--
			}
		}
		for t := end; need > 0; t-- {
			if !on[t] {
				on[t] = true
				need--
				total++
			}
		}
	}
	return total
}

var seed int64 = 2589

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func randomTask() [3]int64 {
	end := nextRandom()%2000 + 1
	start := nextRandom()%end + 1
	duration := nextRandom()%(end-start+1) + 1
	return [3]int64{start, end, duration}
}

func main() {
	lists := make([][][3]int64, 4)
	for l := range lists {
		lists[l] = make([][3]int64, 2000)
		for i := range lists[l] {
			lists[l][i] = randomTask()
		}
	}
	count := int64(len(lists))
	var check int64
	for pass := int64(0); pass < 60; pass++ {
		for l := range lists {
			at := nextRandom() % 2000
			lists[l][at] = randomTask()
		}
		start := check % count
		for i := int64(0); i < count; i++ {
			check = (check*31 + findMinimumTime(lists[(start+i)%count]) + pass) % 1000000007
		}
	}
	fmt.Printf("60 passes over 4 lists of 2000 tasks: checksum %d\n", check)
}
