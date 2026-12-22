// LeetCode #1488 bench -- Go: the star arm (greedy claim of the
// smallest dry day after the last rain) on 20 rounds of 100000
// days: 50000 rain/dry pairs, lakes 1..10000 from the LCG. The
// ordered dry-day set is a disjoint-set "next free dry day" slice.
package main

import "fmt"

func avoidFlood(rains []int64) []int64 {
	n := len(rains)
	ans := make([]int64, n)
	parent := make([]int, n+1)
	for i, lake := range rains {
		if lake == 0 {
			ans[i] = 1
			parent[i] = i
		} else {
			ans[i] = -1
			parent[i] = i + 1
		}
	}
	parent[n] = n
	findNext := func(x int) int {
		root := x
		for parent[root] != root {
			root = parent[root]
		}
		for parent[x] != root {
			parent[x], x = root, parent[x]
		}
		return root
	}
	last := make(map[int64]int)
	for i, lake := range rains {
		if lake > 0 {
			if prev, ok := last[lake]; ok {
				d := findNext(prev + 1)
				if d >= i {
					return nil
				}
				ans[d] = lake
				parent[d] = findNext(d + 1)
			}
			last[lake] = i
		}
	}
	return ans
}

func main() {
	var seed int64 = 1488
	var check int64
	for round := 0; round < 20; round++ {
		rains := make([]int64, 0, 100000)
		for i := 0; i < 50000; i++ {
			seed = (seed*1103515245 + 12345) % 2147483648
			rains = append(rains, 1+(seed/65536)%10000, 0)
		}
		ans := avoidFlood(rains)
		check = (check*131 + int64(len(ans)) + 2) % 1000000007
		for _, x := range ans {
			check = (check*131 + x + 2) % 1000000007
		}
	}
	fmt.Printf("20 rounds of 100000 days: checksum %d\n", check)
}
