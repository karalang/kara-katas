// LeetCode #2323 bench -- Go: the star arm (sort both arrays,
// pair in order, largest ceil(job / worker)) on 20000 random
// cases from the LCG: 20..49 jobs of 1..1000 and as many workers
// of 1..100, drawn jobs first.
package main

import (
	"fmt"
	"sort"
)

func minimumTime(jobs, workers []int64) int64 {
	sort.Slice(jobs, func(i, j int) bool { return jobs[i] < jobs[j] })
	sort.Slice(workers, func(i, j int) bool { return workers[i] < workers[j] })
	var best int64
	for i := range jobs {
		days := (jobs[i] + workers[i] - 1) / workers[i]
		if days > best {
			best = days
		}
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2323
	var check int64
	for c := 0; c < 20000; c++ {
		n := 20 + nextRandom(&seed)%30
		jobs := make([]int64, 0, n)
		workers := make([]int64, 0, n)
		for i := int64(0); i < n; i++ {
			jobs = append(jobs, 1+nextRandom(&seed)%1000)
		}
		for i := int64(0); i < n; i++ {
			workers = append(workers, 1+nextRandom(&seed)%100)
		}
		got := minimumTime(jobs, workers)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("20000 random cases: checksum %d\n", check)
}
