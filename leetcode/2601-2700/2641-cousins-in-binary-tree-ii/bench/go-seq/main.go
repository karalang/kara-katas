// LeetCode #2641 bench -- Go: the star arm (breadth-first
// level sums with sibling/family sums, the queue a slice
// with a head index) on 100 rounds of 32767-slot complete
// trees with values 1..9 from the LCG at seed 2641, each
// round's length and every output slot (shifted by one)
// folded into the checksum. Generation is inside the
// timed region.

package main

import "fmt"

func replaceValueInTree(level []int64) []int64 {
	out := make([]int64, len(level))
	copy(out, level)
	if len(level) == 0 || level[0] == -1 {
		return out
	}
	out[0] = 0
	queue := []int{0}
	for len(queue) > 0 {
		parents := queue
		queue = nil
		var nextTotal int64
		for _, p := range parents {
			for _, child := range [2]int{2*p + 1, 2*p + 2} {
				if child < len(level) && level[child] != -1 {
					nextTotal += level[child]
				}
			}
		}
		for _, p := range parents {
			var family int64
			for _, child := range [2]int{2*p + 1, 2*p + 2} {
				if child < len(level) && level[child] != -1 {
					family += level[child]
				}
			}
			for _, child := range [2]int{2*p + 1, 2*p + 2} {
				if child < len(level) && level[child] != -1 {
					out[child] = nextTotal - family
					queue = append(queue, child)
				}
			}
		}
	}
	return out
}

func main() {
	seed := int64(2641)
	nextRandom := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	fold := func(check, got int64) int64 {
		return (check*131 + got) % 1000000007
	}
	var check int64
	for round := 0; round < 100; round++ {
		level := make([]int64, 32767)
		for i := range level {
			level[i] = nextRandom()%9 + 1
		}
		out := replaceValueInTree(level)
		check = fold(check, int64(len(out)))
		for _, v := range out {
			check = fold(check, v+1)
		}
	}
	fmt.Printf("100 rounds of 32767 complete-tree: checksum %d\n", check)
}
