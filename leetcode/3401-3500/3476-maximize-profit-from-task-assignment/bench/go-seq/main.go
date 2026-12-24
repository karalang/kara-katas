// LeetCode #3476 bench -- Go: the star arm (sort the
// workers and the (skill, profit) pairs, sweep skill
// by skill, add the largest untaken profit for the
// additional worker) on 20 random cases of 100000
// workers and 100000 tasks from the LCG, skills in
// 1..1000 and profits in 1..1000000000, at the
// constraint maximum for both counts. The checksum
// folds in each answer.
package main

import (
	"fmt"
	"sort"
)

type pair struct{ skill, profit int64 }

func maxProfit(workers []int64, tasks []pair) int64 {
	ws := make([]int64, len(workers))
	copy(ws, workers)
	sort.Slice(ws, func(a, b int) bool { return ws[a] < ws[b] })
	pairs := make([]pair, len(tasks))
	copy(pairs, tasks)
	sort.Slice(pairs, func(a, b int) bool {
		if pairs[a].skill != pairs[b].skill {
			return pairs[a].skill < pairs[b].skill
		}
		return pairs[a].profit > pairs[b].profit
	})
	var total, bestRest int64
	i, j := 0, 0
	for i < len(pairs) {
		skill := pairs[i].skill
		for j < len(ws) && ws[j] < skill {
			j++
		}
		hands := 0
		for j+hands < len(ws) && ws[j+hands] == skill {
			hands++
		}
		end := i
		for end < len(pairs) && pairs[end].skill == skill {
			end++
		}
		taken := hands
		if end-i < taken {
			taken = end - i
		}
		for t := i; t < i+taken; t++ {
			total += pairs[t].profit
		}
		if end-i > taken && pairs[i+taken].profit > bestRest {
			bestRest = pairs[i+taken].profit
		}
		i = end
		j += hands
	}
	return total + bestRest
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3476
	var check int64
	for c := 0; c < 20; c++ {
		workers := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			workers = append(workers, 1+nextRandom(&seed)%1000)
		}
		tasks := make([]pair, 0, 100000)
		for i := 0; i < 100000; i++ {
			skill := 1 + nextRandom(&seed)%1000
			profit := 1 + nextRandom(&seed)%1000000000
			tasks = append(tasks, pair{skill, profit})
		}
		check = (check*131 + maxProfit(workers, tasks)) % 1000000007
	}
	fmt.Printf("20 random cases: checksum %d\n", check)
}
